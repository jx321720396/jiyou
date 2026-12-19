extends SceneTree
const Battle = preload("res://src/scripts/stamp_battle.gd")
const Trial = preload("res://src/scenes/weapon_trial.tscn")
const ALLY := Vector2i(2,4)
const ENEMY := Vector2i(2,3)
var count := 0
var failures := 0

func _initialize() -> void:
	run.call_deferred()

func check(ok: bool, name: String) -> void:
	count+=1
	if not ok:
		failures+=1
		printerr("FAIL ",name)

func rules() -> void:
	var b=Battle.new()
	b.hand=["苹果","拳头"]
	b.put("盾",ALLY,true)
	var empty:=Vector2i(0,4)
	check(not b.deploy(0,empty) and not b.deploy(1,empty),"no board slot")
	check(b.play_instant(0,ALLY)==0,"full HP")
	check(b.play_instant(0,ENEMY)==0 and b.play_instant(1,ALLY)==0,"wrong team")
	check(b.play_instant(1,empty)==0 and b.play_instant(0,Vector2i(1,8))==0,"empty / base")
	check(b.play_instant(-1,ALLY)==0 and b.play_instant(2,ENEMY)==0,"bad hand indices")
	check(b.money==30 and b.hand.size()==2,"invalid play is free")
	b.money=9
	b.board[ALLY].hp=8
	check(b.play_instant(0,ALLY)==0 and b.play_instant(1,ENEMY)==0,"insufficient postage")
	b.money=30
	b.board[ALLY].acted=true
	b.board[ALLY].stepped=true
	b.moved=true
	check(b.play_instant(0,ALLY)==1 and b.board[ALLY].hp==9,"clamp healing")
	check(b.board[ALLY].acted and b.board[ALLY].stepped and b.moved,"preserve actions")
	b.board[ENEMY].hp=1
	check(b.play_instant(0,ENEMY)==-1 and not b.board.has(ENEMY),"lethal hit")
	check(b.money==0 and b.hand.is_empty() and b.board.size()==2,"exact cost and occupancy")
	b.result="胜利"
	b.money=30
	b.hand=["拳头"]
	check(b.play_instant(0,Vector2i(2,1))==0,"match complete")

func mouse(pos: Vector2, pressed: bool) -> void:
	var e:=InputEventMouseButton.new()
	e.position=pos
	e.global_position=pos
	e.button_index=MOUSE_BUTTON_LEFT
	e.pressed=pressed
	e.button_mask=MOUSE_BUTTON_MASK_LEFT if pressed else 0
	root.push_input(e,true)

func motion(a: Vector2,b: Vector2,held: bool) -> void:
	var e:=InputEventMouseMotion.new()
	e.position=b
	e.global_position=b
	e.relative=b-a
	e.button_mask=MOUSE_BUTTON_MASK_LEFT if held else 0
	root.push_input(e,true)

func drag(scene: Node,kind: String,target: Vector2i) -> void:
	var idx: int=scene.game.hand.find(kind)
	check(idx>=0,"card in hand: "+kind)
	if idx<0:
		return
	var start: Vector2=scene.cards.get_child(idx).get_global_rect().get_center()
	var end: Vector2=scene.cells[target].get_global_rect().get_center()
	motion(start,start,false)
	mouse(start,true)
	var mid:=start+Vector2(18,0)
	motion(start,mid,true)
	await process_frame
	check(root.gui_is_dragging(),"drag started: "+kind)
	motion(mid,end,true)
	await process_frame
	mouse(end,false)
	await process_frame
	await process_frame
	check(not root.gui_is_dragging() and not scene.dragging,"drag ended: "+kind)

func run() -> void:
	rules()
	var scene=Trial.instantiate()
	root.add_child(scene)
	await process_frame
	scene.choose(1)
	scene.click(ALLY)
	scene.click(ENEMY)
	scene.end_turn()
	await process_frame
	await process_frame
	var b=scene.game
	check(b.hand.has("苹果") and b.hand.has("拳头"),"first resupply")
	check(b.board[ALLY].hp==2 and b.board[ENEMY].hp==5,"setup")
	await drag(scene,"苹果",ENEMY)
	check(b.money==40 and scene.selected==-1 and b.hand.has("苹果"),"invalid drop returns card")
	await drag(scene,"苹果",ALLY)
	check(b.board[ALLY].hp==5 and b.money==30 and not b.hand.has("苹果"),"apple heals 3")
	await drag(scene,"拳头",ENEMY)
	check(b.board[ENEMY].hp==3 and b.money==10 and not b.hand.has("拳头"),"fist deals 2")
	check(b.ready(ALLY) and not b.moved,"target can still act")
	scene.restart()
	scene.choose(1)
	scene.click(ALLY)
	scene.end_turn()
	var i: int=scene.game.hand.find("拳头")
	scene.cards.get_child(i).pressed.emit()
	scene.cells[ENEMY].pressed.emit()
	check(scene.game.board[ENEMY].hp==7 and scene.game.money==20,"click to use")
	scene.restart()
	scene.game.hand.assign(Battle.DECK)
	scene.refresh()
	await process_frame
	await process_frame
	var scroll: ScrollContainer=scene.cards.get_parent()
	check(scroll.get_h_scroll_bar().max_value<=scroll.size.x,"four columns fit")
	scroll.scroll_vertical=1000
	await process_frame
	check(scroll.get_global_rect().has_point(scene.cards.get_child(-1).get_global_rect().get_center()),"last card reachable")
	print("Instant checks ",count," failures ",failures)
	quit(int(failures>0))

