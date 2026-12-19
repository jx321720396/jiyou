"""Isolated rules experiment. Run with Python 3.9+. No Godot dependencies."""
import random, collections, hashlib, itertools
# postage, power, hp, range
stats=[(0,2,20,1),(10,2,3,1),(20,3,5,1),(20,2,3,2),(30,2,2,3),(30,4,2,2)]
deck=[0]+[1]*6+[2]*5+[3]*4+[4]*3+[5]*2

def play(seed,greedy=False,pressure=2):
    rng=random.Random(seed)
    pile=[list(range(s*21+1,s*21+21)) for s in range(2)]
    hands=[[],[]]
    dead=[]
    board={0:(2,0),21:(2,9)}
    hp=[stats[k][2] for k in deck*2]
    def check():
        assert sorted(pile[0]+pile[1]+hands[0]+hands[1]+dead+list(board))==list(range(42))
        assert len(set(board.values()))==len(board)
    def draw(s):
        if pile[s]:
            hands[s].append(pile[s].pop())
            check()
    for s in range(2):
        rng.shuffle(pile[s])
        for _ in range(4):draw(s)
    def target(i):
        x,y=board[i]
        r=stats[deck[i%21]][3]
        choices=[]
        for j,(a,b) in board.items():
            d=abs(x-a)+abs(y-b)
            if i//21!=j//21 and d<=r:choices.append((d,a!=x,j))
        return min(choices)[2] if choices else None
    hits=core=0
    for t in range(1,26):
        for s in range(2):
            if t>1:
                for _ in range(2):draw(s)
            money=min(60,20+10*t)
            spaces=[(x,9-y if s else y) for y in [1,0] for x in range(5) if (x,9-y if s else y) not in board.values()]
            for _ in range(2):
                legal=[i for i in hands[s] if stats[deck[i%21]][0]<=money]
                if not legal or not spaces:break
                i=max(legal,key=lambda i:stats[deck[i%21]][1]) if greedy else rng.choice(legal)
                p=min(spaces,key=lambda p:abs(p[0]-2)) if greedy else rng.choice(spaces)
                hands[s].remove(i)
                board[i]=p
                spaces.remove(p)
                money-=stats[deck[i%21]][0]
                check()
        moves=collections.defaultdict(list)
        for i,(x,y) in board.items():
            if i%21==0 or target(i)!=None:continue
            end=0 if i>=21 else 9
            p=(x,y+(-1 if i>=21 else 1)) if y!=end else (x+(1 if x<2 else -1),y)
            if p not in board.values():moves[p].append(i)
        for p,ids in moves.items():
            if len(ids)==1:board[ids[0]]=p
        check()
        damage=collections.Counter()
        for i in board:
            j=target(i)
            if j!=None:damage[j]+=stats[deck[i%21]][1]
        if pressure and t>=13:
            for s in range(2):
                damage[21*s]+=2+(pressure==2)*sum(i//21!=s and (y<5 if s==0 else y>=5) for i,(x,y) in board.items())
        for j,n in damage.items():
            if j>=21:
                hits+=min(n,hp[j])
                if j==21:core+=min(n,hp[j])
            hp[j]-=n
            if hp[j]<=0:
                dead.append(j)
                del board[j]
        check()
        if min(hp[0],hp[21])<=0:break
    result='timeout' if min(hp[0],hp[21])>0 else 'double' if max(hp[0],hp[21])<=0 else 'win'
    return t,result,hits,core,hashlib.sha256(repr((board,hp,hands,pile,dead)).encode()).hexdigest()

if __name__=='__main__':
    rng=random.Random(81)
    orders=collections.Counter()
    for _ in range(24000):
        a=list(range(4));rng.shuffle(a);orders[tuple(a)]+=1
    print('chi2',sum((orders[p]-1000)**2/1000 for p in itertools.permutations(range(4))))
    assert all(play(i)==play(i) for i in range(20))
    for greedy,count,pressure in [(False,430,0),(False,430,1),(False,430,2),(True,60,2)]:
        turns=hits=core=0
        results=collections.Counter()
        for seed in itertools.count():
            t,r,h,c,_=play(seed,greedy,pressure)
            turns+=t;hits+=h;core+=c;results[r]+=1
            if seed+1>=count:break
        print(greedy,pressure,turns,results,turns/(seed+1),hits/turns,core/turns)



