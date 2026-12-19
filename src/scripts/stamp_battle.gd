extends RefCounted
## Board coordinates are always in player view. Bases are outside the grid.
const AREA := Rect2i(0,0,4,8)
const STATS := {
	"剑":[20,4,5,"上下左右 1 格"], "弓":[30,2,3,"直线 3 格，可越友军攻击单位"],
	"盾":[20,1,9,"上下左右 1 格"],
	"后":[60,4,6,"直线或斜线 4 格"], "相":[30,3,4,"斜线 4 格，贴底可攻本体"],
	"车":[40,3,6,"直线 4 格"], "马":[30,4,4,"相邻直击，日字 +2，遇敌截击"],
	"兵":[10,1,2,"正前方 1 格，可前进，抵中线升变"]
}
const PROMOTIONS := ["后","相","车","马"]
const WAVES := {
	1:[["盾",2,3],["弓",2,1]], 2:[["兵",1,3]], 3:[["相",3,2]],
	4:[["剑",3,3]], 5:[["马",0,3]], 6:[["车",3,1]], 8:[["后",1,1]]
}
const DECK := ["兵","剑","盾","弓","苹果","拳头","兵","相","车","马","后","兵","剑","盾","弓","兵","兵","兵"]
var board := {}
var hand: Array = []
var draw_index := 0
var turn := 0
var money := 0
var moved := false
var result := ""
var events: Array[String] = []
var rng := RandomNumberGenerator.new()
var hp := {true:20,false:20}

# Instant stamps have no board stats or deployment footprint.
const INSTANTS := {
	"苹果": {"cost":10, "delta":3, "hint":"拖到受伤的友方邮票上，最多回复 3 点生命。"},
	"拳头": {"cost":20, "delta":-2, "hint":"拖到敌方邮票上，立即造成 2 点伤害。"}
}

static func price(kind: String) -> int:
	return INSTANTS[kind].cost if INSTANTS.has(kind) else STATS[kind][0]

# Return the actual change, clamped to the unit's current cap and remaining life.
# Zero means that the drop must not consume the card or postage.
func instant_delta(i: int, p: Vector2i) -> int:
	if result!="" or i<0 or i>=hand.size() or not board.has(p):
		return 0
	var kind: String = hand[i]
	if not INSTANTS.has(kind) or money < price(kind):
		return 0
	var delta: int = INSTANTS[kind].delta
	var unit: Dictionary = board[p]
	if unit.ally != (delta > 0):
		return 0
	return clampi(unit.hp+delta,0,unit.cap)-unit.hp

func play_instant(i: int, p: Vector2i) -> int:
	var delta := instant_delta(i,p)
	if delta == 0:
		return 0
	var kind: String = hand.pop_at(i)
	var target: Dictionary = board[p]
	money -= price(kind)
	target.hp += delta
	events.append("%s → %s%s  %+d%s" % [kind,coord(p),target.kind,delta," 击破" if target.hp == 0 else ""])
	if target.hp == 0:
		board.erase(p)
	return delta


func _init(seed_value: int = 42) -> void:
	rng.seed = seed_value
	begin()

func put(kind: String, p: Vector2i, ally: bool) -> void:
	var stats: Array = STATS[kind]
	board[p] = {"kind":kind,"ally":ally,"atk":stats[1],"hp":stats[2],"cap":stats[2],
		"growth":0,"born":turn,"acted":false,"stepped":false}

func begin() -> void:
	turn += 1
	moved = false
	money = mini(60,20+10*turn)
	for u in board.values():
		u.acted=false
		u.stepped=false
	for wave in WAVES.get(turn,[]):
		var p := Vector2i(wave[1],wave[2])
		if not board.has(p):
			put(wave[0],p,false)
			events.append("敌方%s落在 %s" % [wave[0],coord(p)])
		else:
			events.append("%s 被占，敌方%s未能入场" % [coord(p),wave[0]])
	for i in range(4 if turn==1 else 2):
		if draw_index < DECK.size():
			hand.append(DECK[draw_index])
			draw_index += 1
	events.append("第 %d 回合 · 我方行动" % turn)

func coord(p: Vector2i) -> String:
	return "ABCD"[p.x]+str(8-p.y)

func vacant(p: Vector2i) -> bool:
	return AREA.has_point(p) and not board.has(p)

func can_place(i: int, p: Vector2i) -> bool:
	if result!="" or i<0 or i>=hand.size() or not vacant(p):
		return false
	return not INSTANTS.has(hand[i]) and money>=price(hand[i]) and p.y >= (6 if hand[i]=="兵" else 4)

func deploy(i: int, p: Vector2i) -> bool:
	if not can_place(i,p):
		return false
	var k: String = hand.pop_at(i)
	money -= STATS[k][0]
	put(k,p,true)
	return true

func ready(p:Vector2i, ally:bool=true) -> bool:
	return result=="" and board.has(p) and board[p].ally==ally and not board[p].acted

func can_move(a: Vector2i, b: Vector2i) -> bool:
	if not ready(a) or a.distance_squared_to(b)!=1 or not AREA.has_point(b):
		return false
	var u: Dictionary=board[a]
	if u.stepped:
		return false
	if u.kind=="兵" and b.y<a.y:
		return vacant(b) or (board[b].ally and board[b].kind!="兵")
	return not moved and u.born<turn and vacant(b) and (u.kind!="兵" or a.y==b.y)

func relocate(a:Vector2i,b:Vector2i) -> void:
	var u:Dictionary=board[a]
	board.erase(a)
	if board.has(b):
		board[a]=board[b]
		events.append("%s 兵与%s换位" % [coord(a),board[a].kind])
	board[b]=u
	u.stepped=true
	if u.kind=="兵" and a.y!=b.y:
		u.growth+=1
		var gain:=1
		if b.y==(4 if u.ally else 3):
			u.kind=PROMOTIONS[rng.randi_range(0,3)]
			gain+=u.growth
			events.append("%s 兵升为%s" % [coord(b),u.kind])
		u.atk+=gain
		u.hp+=gain
		u.cap+=gain

func shift(a: Vector2i,b: Vector2i) -> bool:
	if not can_move(a,b):
		return false
	if board[a].kind!="兵" or a.y==b.y:
		moved=true
	relocate(a,b)
	return true

func ordered(ally: bool) -> Array[Vector2i]:
	var cells: Array[Vector2i] = []
	for row in range(8):
		for col in range(4):
			var p := Vector2i(col,row if ally else 7-row)
			if board.has(p) and board[p].ally==ally:
				cells.append(p)
	return cells
func in_range(p: Vector2i,q: Vector2i) -> bool:
	var u: Dictionary = board[p]
	var d := q-p
	var a := d.abs()
	var n := maxi(a.x,a.y)
	var straight := a.x*a.y==0
	if n==0:
		return false
	match u.kind:
		"兵": return d==(Vector2i.UP if u.ally else Vector2i.DOWN)
		"剑","盾": return straight and n==1
		"马": return n==1 and straight or a.x*a.y==2

		"相":
			if a.x!=a.y: return false
		"车","弓":
			if not straight: return false
		"后":
			if not straight and a.x!=a.y: return false
	if n>(3 if u.kind=="弓" else 4):
		return false
	for i in range(1,n):
		var mid := p+d.sign()*i
		if board.has(mid) and (u.kind!="弓" or board[mid].ally!=u.ally):
			return false
	return true


func hit(p:Vector2i,q:Vector2i,ally:bool=true) -> Dictionary:
	if not ready(p,ally) or not board.has(q) or board[q].ally==ally or not in_range(p,q):
		return {}
	var power:int=board[p].atk
	var d:=q-p
	if board[p].kind=="马" and abs(d.x*d.y)==2:
		var step:=Vector2i(signi(d.x),0) if abs(d.x)==2 else Vector2i(0,signi(d.y))
		for i in [1,2]:
			var stop:Vector2i=p+step*i
			if board.has(stop) and board[stop].ally!=ally:
				return {"target":stop,"power":power}
		power+=2
	return {"target":q,"power":power}

func strike(p:Vector2i,q:Vector2i,ally:bool=true) -> bool:
	var plan:=hit(p,q,ally)
	if plan.is_empty():
		return false
	var t:Vector2i=plan.target
	var victim:Dictionary=board[t]
	board[p].acted=true
	victim.hp-=plan.power
	events.append("%s%s → %s%s  −%d%s" % [coord(p),board[p].kind,coord(t),victim.kind,plan.power," 击破" if victim.hp<=0 else ""])
	if victim.hp<=0:
		board.erase(t)
	return true

func can_siege(p:Vector2i,ally:bool=true) -> bool:
	if not ready(p,ally) or (p.y>=4 if ally else p.y<4):
		return false
	var reach:int={"弓":3,"车":4,"后":4}.get(board[p].kind,1)
	var distance:=p.y+1 if ally else 8-p.y
	if distance>reach:
		return false
	for i in range(1,distance):
		if board.has(p+Vector2i(0,-i if ally else i)):
			return false
	return true

func siege(p:Vector2i,ally:bool=true) -> bool:
	if not can_siege(p,ally):
		return false
	var u:Dictionary=board[p]
	u.acted=true
	hp[not ally]=maxi(0,hp[not ally]-u.atk)
	events.append("%s%s → %s本体 −%d" % [coord(p),u.kind,"敌方" if ally else "我方",u.atk])
	if hp[not ally]==0:
		result="胜利" if ally else "失败"
		events.append(result)
	return true

func guard(p:Vector2i,ally:bool=true) -> bool:
	if not ready(p,ally):
		return false
	var u:Dictionary=board[p]
	u.acted=true
	if u.hp<u.cap:
		u.hp+=1
		events.append("%s%s 守备 +1" % [coord(p),u.kind])
	return true

func enemy_attack(p:Vector2i) -> bool:
	if siege(p,false):
		return true
	var dist:=999
	var target:=Vector2i(-1,-1)
	for q in ordered(true):
		if p.distance_squared_to(q)<dist and not hit(p,q,false).is_empty():
			target=q
			dist=p.distance_squared_to(q)
	return dist<999 and strike(p,target,false)

func resolve() -> void:
	if result!="":
		return
	for p in ordered(true):
		guard(p)
	events.append("敌方行动")
	for p in ordered(false):
		# A pawn can exchange places with an ally that has already acted.
		if not ready(p,false):
			continue
		if enemy_attack(p):
			if result!="":
				return
			continue
		var q:=p+Vector2i.DOWN
		var swap:bool = board[p].kind=="兵" and board.has(q) and not board[q].ally and board[q].kind!="兵"
		if swap or (vacant(q) and board[p].kind!="弓"):
			relocate(p,q)
			p=q
			if enemy_attack(p):
				if result!="":
					return
				continue
		guard(p,false)
	if events.size()>40:
		events=events.slice(-40)
	begin()

