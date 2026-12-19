extends Control
const Battle = preload("res://src/scripts/stamp_battle.gd")
var game = Battle.new()
var selected := -1
var origin := Vector2i(-1,-1)
var cells := {}
var status: Label
var info: Label
var log_text: RichTextLabel
var cards: GridContainer
var finish: Button
var enemy_base: Button
var own_base: Label
var defend: Button

const INSTANT_ART := {
	"苹果":preload("res://assets/art/sprites/basic/stamp_apple.png"),
	"拳头":preload("res://assets/art/sprites/basic/stamp_fist.png")
}
const POSTMARK := preload("res://assets/art/ui/ui_postmark.png")
var dragging := false

func instant_drag(_pos: Vector2, i: int) -> Variant:
	if game.result!="" or i<0 or i>=game.hand.size():
		return null
	var kind: String = game.hand[i]
	if not INSTANT_ART.has(kind) or game.money < Battle.price(kind):
		return null
	selected=i
	origin=Vector2i(-1,-1)
	dragging=true
	info.text=Battle.INSTANTS[kind].hint
	refresh_cells()
	var preview:=Control.new()
	var picture:=instant_picture(kind,72)
	picture.position=Vector2(-36,-62)
	picture.modulate.a=0.82
	preview.add_child(picture)
	cards.get_child(i).set_drag_preview(preview)
	return {"kind":kind, "index":i, "battle":game}

func accepts_instant(_pos: Vector2, data: Variant, p: Vector2i) -> bool:
	if not dragging or not (data is Dictionary) or data.get("battle")!=game:
		return false
	return selected>=0 and selected<game.hand.size() and data.get("index")==selected \
		and data.get("kind")==game.hand[selected] and game.instant_delta(selected,p)!=0

func drop_instant(pos: Vector2, data: Variant, p: Vector2i) -> void:
	if accepts_instant(pos,data,p):
		use_instant(p)

func _notification(what: int) -> void:
	if what == NOTIFICATION_DRAG_END and dragging:
		dragging=false
		reset_selection()

func use_instant(p: Vector2i) -> void:
	var kind: String=game.hand[selected]
	var delta: int=game.play_instant(selected,p)
	if delta==0:
		reset_selection()
		return
	dragging=false
	reset_selection()
	# The target stays in place. Stamp only the spent hand card.
	var cell: Button=cells[p]
	var center:=cell.position+cell.size/2
	var effect:=Control.new()
	effect.mouse_filter=Control.MOUSE_FILTER_IGNORE
	effect.position=center
	add_child(effect)
	var paper:=instant_picture(kind,62)
	paper.position=Vector2(-31,-31)
	paper.pivot_offset=Vector2(31,31)
	effect.add_child(paper)
	var mark:=instant_picture(kind,62)
	mark.texture=POSTMARK
	mark.visible=false
	paper.add_child(mark)
	var change:=Label.new()
	change.text="%+d" % delta
	change.mouse_filter=Control.MOUSE_FILTER_IGNORE
	change.add_theme_font_size_override("font_size",26)
	change.add_theme_color_override("font_color",Color("94ffad" if delta>0 else "ff8877"))
	change.add_theme_constant_override("outline_size",7)
	change.position=Vector2(10,-40)
	effect.add_child(change)
	var tween:=effect.create_tween()
	tween.tween_property(paper,"scale",Vector2(0.9,0.9),0.08)
	tween.tween_callback(mark.show)
	tween.tween_interval(0.12)
	tween.tween_property(paper,"modulate:a",0.0,0.18)
	tween.parallel().tween_property(change,"position:y",-62.0,0.28)
	tween.tween_property(change,"modulate:a",0.0,0.15)
	tween.tween_callback(effect.queue_free)

func instant_picture(kind: String,side: int) -> TextureRect:
	var picture:=TextureRect.new()
	picture.texture=INSTANT_ART[kind]
	picture.expand_mode=TextureRect.EXPAND_IGNORE_SIZE
	picture.size=Vector2(side,side)
	picture.texture_filter=CanvasItem.TEXTURE_FILTER_NEAREST
	picture.mouse_filter=Control.MOUSE_FILTER_IGNORE
	return picture


func text_at(value: String, x: int, y: int, font: int, color: String="e5e7ee") -> Label:
	var l := Label.new()
	l.position=Vector2(x,y)
	l.text=value
	l.add_theme_font_size_override("font_size",font)
	l.modulate=Color(color)
	add_child(l)
	return l

func button(title: String, x: int, y: int, w: int, h: int, action: Callable) -> Button:
	var b := Button.new()
	b.position=Vector2(x,y)
	b.size=Vector2(w,h)
	b.text=title
	b.pressed.connect(action)
	add_child(b)
	return b

func _ready() -> void:
	text_at("集邮   /   边境试战",34,24,26,"ffda94")
	status=text_at("",34,78,18)
	text_at("手牌    ·    牌名 / 邮资",34,126,16,"9bbacd")
	cards=GridContainer.new()
	cards.columns=4
	var hand_scroll:=ScrollContainer.new()
	hand_scroll.position=Vector2(34,156)
	hand_scroll.size=Vector2(352,246)
	add_child(hand_scroll)
	hand_scroll.add_child(cards)
	info=text_at("",34,414,16,"ffda94")

	text_at("绿色可部署或移动，橙色可攻击。\n苹果、拳头可拖放或点选目标。\n未攻击的牌在结束时自动守备。\n牌面显示攻击 / 当前生命。",34,498,16)
	defend=button("守备",34,632,88,50,defend_selected)
	finish=button("结束回合",132,632,121,50,end_turn)
	button("重开",263,632,84,50,restart)
	enemy_base=button("",410,12,400,46,attack_base)
	own_base=text_at("",510,661,20,"97dbff")
	for x in range(4):
		text_at("ABCD"[x],452+x*101,63,16)
	for y in range(8):
		var top:=88+y*68+(14 if y>=4 else 0)
		text_at(str(8-y),380,top+20,16)
		for x in range(4):
			var p:=Vector2i(x,y)
			var b:=button("",410+x*101,top,97,64,click.bind(p))
			b.add_theme_font_size_override("font_size",16)
			cells[p]=b
			b.set_drag_forwarding(Callable(),accepts_instant.bind(p),drop_instant.bind(p))
	text_at("行动记录",856,28,22,"ffda94")
	log_text=RichTextLabel.new()
	log_text.position=Vector2(856,77)
	log_text.size=Vector2(395,400)
	log_text.scroll_following=true
	log_text.add_theme_constant_override("line_separation",5)
	add_child(log_text)
	text_at("突破防线",856,501,20,"ffda94")
	text_at("越过中线，射程能到达对方底排外一格，\n且正前方无牌，才可点击敌方本体。\n\n每回合可调整一张旧牌。兵前进不占\n调整次数，遇静止友军可换位。",856,547,16)
	refresh()

func restart() -> void:
	game=Battle.new(randi())
	reset_selection()

func reset_selection() -> void:
	selected=-1
	origin=Vector2i(-1,-1)
	refresh()

func end_turn() -> void:
	game.resolve()
	reset_selection()

func defend_selected() -> void:
	game.guard(origin)
	reset_selection()

func attack_base() -> void:
	game.siege(origin)
	reset_selection()

func choose(i:int) -> void:
	selected=i if selected!=i else -1
	origin=Vector2i(-1,-1)
	refresh()

func click(p:Vector2i) -> void:
	if game.result!="":
		return
	if selected>=0 and Battle.INSTANTS.has(game.hand[selected]):
		use_instant(p)
		return
	if game.deploy(selected,p) or game.shift(origin,p):
		origin=p
		selected=-1
		refresh()
	elif game.strike(origin,p):
		reset_selection()
	elif game.board.has(p):
		origin=p if origin!=p else Vector2i(-1,-1)
		selected=-1
		refresh()
	else:
		reset_selection()

func refresh() -> void:
	status.text="回合 %d　邮资 %d　调位 %d/1" % [game.turn,game.money,int(not game.moved)]
	finish.disabled=game.result!=""
	finish.text="结束回合" if game.result=="" else game.result
	defend.disabled=not game.ready(origin)
	enemy_base.disabled=not game.can_siege(origin)
	enemy_base.text="敌方本体　%d / 20%s" % [game.hp[false],"　点击攻击" if not enemy_base.disabled else ""]
	own_base.text="我方本体　%d / 20" % game.hp[true]
	for c in cards.get_children():
		cards.remove_child(c)
		c.queue_free()
	for i in range(game.hand.size()):
		var k:String=game.hand[i]
		var btn:=Button.new()
		btn.custom_minimum_size=Vector2(78,52)
		btn.text="%s  %d" % [k,Battle.price(k)]
		if Battle.INSTANTS.has(k):
			btn.text="%s\n%d" % [k,Battle.price(k)]
			btn.add_theme_font_size_override("font_size",14)
			btn.icon=INSTANT_ART[k]
			btn.add_theme_constant_override("icon_max_width",28)
			btn.tooltip_text=Battle.INSTANTS[k].hint
			btn.set_drag_forwarding(instant_drag.bind(i),Callable(),Callable())
		btn.modulate=Color("ffda94") if i==selected else Color.WHITE
		btn.pressed.connect(choose.bind(i))
		btn.disabled=game.result!=""
		cards.add_child(btn)
	var kind:String=game.hand[selected] if selected>=0 else ""
	info.text="每张牌每回合攻击或守备一次。\n守备回复 1 点，不超过生命上限。"
	if game.board.has(origin):
		var u:Dictionary=game.board[origin]
		kind=u.kind
		info.text="%s　攻击 %d　生命 %d/%d%s\n%s" % [kind,u.atk,u.hp,u.cap,"　已行动" if u.acted else "",Battle.STATS[kind][3]]
	elif Battle.INSTANTS.has(kind):
		info.text="%s   邮资 %d   即用票\n%s" % [kind,Battle.price(kind),Battle.INSTANTS[kind].hint]
		if game.money<Battle.price(kind):
			info.text+="\n邮资不足"
	elif kind!="":
		var stats:Array=Battle.STATS[kind]
		info.text="%s   基础攻击 %d   生命 %d\n%s" % [kind,stats[1],stats[2],stats[3]]
	refresh_cells()

func refresh_cells() -> void:
	for p in cells:
		var b:Button=cells[p]
		var color:="402c39" if p.y<4 else "203950"
		b.text=""
		b.tooltip_text=""
		if game.board.has(p):
			var u:Dictionary=game.board[p]
			b.text="%s%s\n%d / %d" % [u.kind," · 已动" if u.acted else "",u.atk,u.hp]
			color="246692" if u.ally else "983f46"
			if u.acted:
				color="314358"
		if game.can_place(selected,p) or game.can_move(origin,p):
			color="29755c"
			if game.board.has(p):
				b.text+="  换"
		var plan:Dictionary=game.hit(origin,p)
		if not plan.is_empty():
			color="ab591f"
			b.text+="  −%d" % plan.power
			if plan.target!=p:
				b.text="%s\n%s拦截" % [game.board[p].kind,game.coord(plan.target)]
				b.tooltip_text="实际命中 %s，伤害 %d" % [game.coord(plan.target),plan.power]
		var delta: int=game.instant_delta(selected,p)
		if delta!=0:
			color="29755c" if delta>0 else "ab591f"
			b.text="%s  %+d\n生命 %d → %d" % [game.board[p].kind,delta,game.board[p].hp,game.board[p].hp+delta]
		if p==origin:
			color="96712e"
		var style:=StyleBoxFlat.new()
		style.bg_color=Color(color)
		style.set_corner_radius_all(5)
		b.add_theme_stylebox_override("normal",style)
		var hover:=style.duplicate() as StyleBoxFlat
		hover.bg_color=style.bg_color.lightened(.2)
		b.add_theme_stylebox_override("hover",hover)
	log_text.text="\n".join(game.events)
