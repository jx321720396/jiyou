require('./stamp_pixel.cjs')(({K,N,B,T,V,M,I,G,Y,O,R,D,F,S,L,A,P,U,Z,X,tau,rnd,round,cos,sin,dot,rect,line,path,poly,oval,ring,star,box,sea,card,sheet,brass,dims})=>{
const face=0x000000ff
function crew(i){const [W,H,im]=dims()
 let ghost=i===5,cap=i===0||ghost,pir=i===3,gun=i===4,nav=i===1,sail=i===2
 let coat=[N,T,I,R,O,T][i],hi=[B,V,X,O,G,M][i],gold=ghost?M:Y,skin=ghost?M:S,hair=ghost?V:cap?X:nav?O:D
 sea(75,ghost||pir)
 // rigging and deck
 for(let x of [10,53]){line(D,x,0,x-5,93,2);for(let j=0;j<6;j++)line(O,x-5,j*9+13,x+3,j*9+10)}
 rect(D,4,84,56,5);rect(G,4,84,56,1)
 for(let x=7;x<60;x+=9)rect(O,x,89,3,14)
 rect(ghost?T:O,4,101,56,23)
 for(let y of [101,105,111,119])line(D,4,y,59,y)
 for(let x=-40;x<110;x+=22)line(D,32,101,x,124)
 oval(K,31,112,21,4)
 if(!sail){
 poly(K,19,51,42,51,53,97,40,94,33,99,10,97)
 poly(coat,21,52,41,52,50,94,38,90,14,94)
 poly(D,24,65,37,64,45,94,17,94)
 path(gold,20,63,13,95,22,93)
 }
 // boots
 for(let d of [-1,1]){
 let x=31+d*8
 line(K,31+d*4,71,x,97,7);line(B,29+d*5,72,x-1,93,5)
 rect(K,x-3,90,10,21);rect(D,x-2,92,7,16);rect(O,x-2,94,2,12)
 rect(K,x-4,89,12,5);rect(O,x-3,90,10,2);rect(gold,x-2,91,2,2)
 oval(K,x+1+d*2,110,7,3);rect(L,x-2+d*3,108,5,1)
 }
 // jacket
 poly(K,13,51,25,43,38,43,50,51,43,65,46,81,33,78,30,74,25,80,15,83,20,62)
 poly(coat,15,52,26,45,37,45,48,52,40,64,44,79,34,76,30,72,25,78,17,80,22,63)
 if(sail)for(let j=52;j<77;j+=5)rect(B,20,j,22,2)
 poly(I,23,46,39,46,31,66)
 poly(hi,17,50,24,48,29,65,21,56);poly(hi,39,47,44,51,34,64)
 path(gold,18,52,26,63,24,75,17,79);path(gold,43,51,36,63,37,75,43,78)
 for(let j=58;j<67;j+=4)for(let x of [26,36])rect(gold,x,j,2,2)
 rect(K,20,66,23,6);rect(pir||cap?R:O,20,67,22,3);box(gold,28,66,6,4)
 // sleeves
 for(let d of [-1,1]){
 let x=31+15*d,a=31+19*d,y=d===1?62:71
 line(K,x-4,49,a-4,y-4,10);line(coat,x-3,50,a-3,y-3,8)
 line(hi,x-3,51,a-3,y-4,2)
 if(cap||gun){oval(O,x,51,6,3);rect(gold,x-4,49,8,2);for(let j=-4;j<5;j+=2)rect(G,x+j,52,1,4)}
 rect(K,a-4,y-3,9,5);rect(gold,a-3,y-2,7,2);oval(K,a,y+4,4);oval(skin,a,y+4,3)
 }
 // hair, face, scarf
 oval(K,31,34,14,15);oval(hair,31,35,13,12)
 if(nav)for(let j=0;j<6;j++)oval(j%2?O:G,20-j,40+j*3,3)
 // Portraits share a pure black silhouette. The visible eye and hair carry the colour.
 if(cap){
  poly(face,22,28,42,29,41,34,46,38,42,38,42,42,39,45,29,46,23,39)
  path(hair,33,32,36,32,40,33)
  line(ghost?M:I,36,35,39,34);dot(38,35,ghost?I:Y)
 }else{
  oval(face,32,34,10,11);oval(face,34,33,9,10)
  for(let x of [30,39]){
   if(gun||pir)line(pir?Y:X,x-2,32,x+1,33)
   rect(pir?Y:I,x,34,2,nav?2:3)
  }
 }
 rect(hair,21,29,5,9)
 if(pir){line(L,23,29,41,39);oval(D,30,35,3);line(L,28,33,31,33);ring(Y,21,39,2)}
 if(cap||gun||pir){
  if(cap){
   poly(hair,23,35,30,40,37,39,42,40,41,45,35,50,26,46)
   path(ghost?M:I,31,41,37,39,43,41);line(face,34,42,39,42)
   path(ghost?T:L,26,40,28,44,33,47)
  }else{
   poly(hair,23,35,29,40,35,38,43,40,41,45,34,50,25,45)
   path(face,30,41,34,40,39,41);path(L,26,40,28,44,33,47)
  }
 }
 if(cap||gun){
 poly(K,7,17,19,21,25,13,36,12,43,21,56,17,50,28,38,30,15,29)
 poly(coat,10,20,21,23,27,15,35,14,42,23,53,20,48,26,16,27)
 path(gold,9,19,20,22,26,14,36,13,42,22,54,19,49,27,16,28,9,19)
 star(32,22,4,gold);dot(32,22,I)
 if(!gun){poly(ghost?M:R,18,22,11,14,12,8,19,12,22,19);line(I,13,11,20,21)}
 }else{
 oval(K,31,25,14,6);oval(pir?R:nav?T:I,31,24,13,5)
 rect(pir?R:nav?V:B,17,26,28,4);line(gold,18,27,43,27)
 if(pir)poly(R,20,26,8,34,17,33,12,42,22,30)
 else star(33,25,3,G)
 }
 if(nav){path(Y,46,52,33,74,55,74,46,52);ring(Y,46,52,2);line(G,38,66,53,66);line(I,46,52,42,76)}
 else if(gun){line(K,9,80,53,38,6);line(X,10,81,54,39,3);line(O,9,82,34,58,5);poly(D,8,77,20,73,22,78,12,89);rect(G,26,67,6,4);ring(Y,32,69,3);line(K,51,37,57,43,2);oval(S,16,76,3);oval(S,43,54,3)}
 else if(sail){for(let j=0;j<4;j++)ring(j%2?Y:O,49+j,78,6,12);line(Y,47,68,54,70,2)}
 else {poly(K,48,67,54,65,57,30,53,40);poly(ghost?M:I,49,65,53,64,56,35,52,45);line(B,51,62,55,40);line(gold,45,63,56,65,2);ring(G,50,67,5);oval(gold,49,72,2)}
 if(ghost)for(let j=0;j<im.length;j++)if([F,S,O,G,Y,R,D,L,X].includes(im[j]))im[j]=[V,M,N,T,M,V,K,V,M][[F,S,O,G,Y,R,D,L,X].indexOf(im[j])]
}
const people='captain navigator sailor pirate musketeer ghost_captain'.split(' ')
people.slice(0,5).forEach((id,i)=>card(id,1,2,()=>crew(i)))
function table(){const [W,H]=dims()
 for(let j=0;j<H;j++){rect([D,O,L,O,O][j%5],0,j,W,1);if(j%12===0)rect(K,0,j,W,1)}
 for(let i=0;i<W*2;i++)rect(i%3?D:G,rnd()*dims()[0],rnd()*H,rnd()*11,1)
}
card('compass',1,1,()=>{
 const [ink,night,blue,sea,teal,sky,mint,ivory,lemon,gold,amber,copper,umber,scarlet,red,wine]=
  ['060918','101932','142c4d','165176','238999','48b3bb','a0efdc','fff7d1',
   'ffdf82','f6b24d','ca7135','87402b','45212c','ff6241','d12732','861836'].map(h=>parseInt(h+'ff',16))
 // Starlight and a thin band of dawn on the open sea.
 for(const [y,c] of [[0,night],[8,blue],[17,sea],[23,teal],[28,sky],[32,mint],[34,gold],[35,sea],[40,blue],[44,sea],[50,blue],[57,night]])
  rect(c,0,y,64,64-y)
 for(let j=0;j<46;j++)dot(rnd()*63,rnd()*25,j%4?teal:mint)
 star(9,18,2,mint);dot(39,5,lemon)
 path(teal,43,7,47,4,51,10,58,12)
 star(51,10,3,ivory);dot(47,4,ivory);dot(58,12,mint)
 rect(sky,1,23,7,1);rect(mint,55,29,9,1)
 poly(blue,0,30,4,32,7,32,14,35,0,35)
 poly(night,64,31,59,33,56,35,63,35)
 for(let i=0;i<52;i++){
  let y=36+rnd()*16
  rect(y<40?teal:y<44?sea:y<51?teal:sea,rnd()*64,y,2+rnd()*7,1)
 }
 // Suspension bow and knurled stem at eleven o'clock.
 for(let r=6;r>=3;r--)ring([ink,gold,copper,ink][6-r],19,10,r)
 path(ivory,14,10,15,7,18,5,20,5)
 line(ink,19,11,24,18,6);line(amber,20,12,24,17,4);line(lemon,20,13,23,17)
 // Case depth, outer bevel and sunlit edge.
 const cx=32,cy=31
 oval(ink,cx,cy+3,23)
 for(let x=-21;x<=21;x++){
  const y=round(Math.sqrt(22*22-x*x))
  rect(x%3===0?umber:x<-6?amber:copper,cx+x,cy+y,1,3)
 }
 for(let y=-23;y<=23;y++)for(let x=-23;x<=23;x++){
  const r=Math.hypot(x,y),a=(x+y)/32
  if(r>23)continue
  let c=ink
  if(r<22)c=a<-.48?ivory:a<.4?gold:amber
  if(r<21)c=a<-.7?lemon:a<-.1?gold:a<.6?amber:copper
  if(r<19.8)c=umber
  if(r<19)c=a<0?amber:lemon
  if(r<18)c=ink
  if(r<17)c=y<-7?sea:y<2?blue:night
  dot(cx+x,cy+y,c)
 }
 // Minute ticks, cardinal lettering and eight-point wind rose.
 for(let j=0;j<40;j++){
  const a=j*tau/40
  if(j%10===0||j%10===1||j%10===9)continue
  const point=r=>[cx+cos(a)*r,cy+sin(a)*r]
  if(j%5===0)line(gold,...point(14),...point(16))
  else dot(...point(16),sky)
 }
 function letter(x,y,rows){
  rows.forEach((row,j)=>[...row].forEach((bit,i)=>{if(bit==='1')dot(x+i,y+j,ivory)}))
 }
 letter(30,15,['10001','11001','10101','10011','10001'])
 letter(45,29,['1111','1000','1110','1000','1111'])
 letter(30,43,['1111','1000','1111','0001','1111'])
 letter(15,29,['10001','10001','10101','10101','01010'])
 ring(teal,cx,cy,9)
 for(let j=0;j<8;j++){
  let a=j*tau/8,x=cos(a),y=sin(a),r=j%2?8:10
  let point=[cx+x*r,cy+y*r]
  poly(j%2?teal:lemon,...point,cx-3*y,cy+3*x,cx,cy)
  poly(j%2?sea:amber,...point,cx+3*y,cy-3*x,cx,cy)
 }
 // A tapered red north needle casts a shadow across the rose.
 poly(ink,40,17,36,34,25,47,29,31)
 poly(red,39,17,36,33,29,30)
 poly(scarlet,39,17,32,31,29,30)
 poly(sky,25,45,29,29,35,32)
 poly(ivory,25,45,29,29,32,31)
 oval(ink,cx,cy,4);oval(amber,cx,cy,3);oval(lemon,cx,cy-1,2)
 oval(umber,cx,cy,1);dot(cx-1,cy-1,ivory)
 star(15,19,3,ivory)
 // Only the thumb and little finger wrap around the front of the case.
 const black=0x000000ff
 poly(black,0,63,0,58,9,52,11,52,9,48,8,43,8,39,10,37,12,37,14,39,15,44,
  19,48,24,51,31,54,36,54,41,52,44,49,46,46,47,45,49,45,51,47,51,50,
  47,55,41,58,34,61,29,63)
},'voyage',{framed:false})
card('spyglass',2,1,()=>{
 sea(37);for(let j=0;j<4;j++){
 let x=14+j*23,y=46-j*9,r=4+j*2
 for(let [c,d] of [[K,2],[G,1],[O,0],[j%2?T:D,-1]])poly(c,x,y-r-d,x+24,y-r-9-d,x+24,y+r-9+d,x,y+r+d)
 line(Y,x,y-r+1,x+24,y-r-8,2)
 oval(K,x,y,4,r+2);oval(G,x+1,y,4,r+1);line(I,x,y-r+1,x+1,y-1,2)
 }oval(K,107,10+9,8,14);oval(Y,107,19,7,13);oval(N,108,19,6,11);oval(V,109,17,4,7);oval(I,110,14,2,3)
})
card('chart',2,1,()=>{
 table();poly(O,14,13,111,9,117,51,13,56);poly(Y,12,11,110,8,115,49,11,54)
 poly(X,15,14,106,10,112,47,14,52)
 for(let j=20;j<110;j+=10)line(G,j,13,j,48)
 for(let j=18;j<50;j+=9)line(G,14,j,110,j)
 for(let [x,y,r] of [[29,27,12],[43,22,6],[55,41,5],[95,39,8],[81,33,4]]){
 oval(T,x,y,r,r-3);oval(V,x,y-2,r-1,r-4);poly(O,x-4,y,x,y-7,x+5,y);line(I,x-1,y-6,x+2,y-5)}
 for(let j=0;j<63;j+=4)line(D,29+j,34+sin(j/6)*6,31+j,34+sin((j+2)/6)*6)
 line(R,86,23,95,32,2);line(R,95,23,86,32,2)
 for(let x of [13,112]){rect(G,x-3,9,7,45);rect(I,x-1,9,2,44);oval(O,x,53,4,2)}
})
card('anchor',1,2,()=>{
 const [ink,abyss,trench,blue,sea,light,ray,weed,jade,steel,iron,frost,silver,bronze,gold,spark]=
  ['060f20','091731','0a2442','0e3856','10516c','176d81','238f99','116066','24958b','2f5772','17314c','d1ffeb','73b3bd','975542','edaa53','ffe59a'].map(s=>parseInt(s+'ff',16))
 // Turquoise light narrows and fades toward the bottom.
 const water=[abyss,trench,blue,sea,light,ray,0x40b8b4ff]
 for(let y=0;y<100;y++)for(let x=0;x<64;x++){
  const a=x+y*.41,b=x+y*.26
  let l=4.75-y*.049+sin(x*.16+y*.05)*.17
  if((a>21&&a<31)||(b>47&&b<51)||a<6)l+=1.45-y*.014
  if(a>12&&a<15||b>42&&b<44||a>36&&a<37)l+=.78
  dot(x,y,water[Math.max(0,Math.min(6,Math.floor(l+((x+y)%2)*.15)))])
 }
 for(let j=0;j<100;j++){
  const x=rnd()*64,y=rnd()*93
  dot(x,y,j%5?y<40?ray:sea:silver)
 }
 for(const [x,y,d] of [[9,27,1],[19,21,1],[13,17,1],[52,65,-1],[60,69,-1]]){
  const c=y<40?blue:trench
  poly(c,x-3*d,y,x,y-1,x+3*d,y,x,y+1)
  poly(c,x-3*d,y,x-5*d,y-2,x-5*d,y+2)
 }
 function grass(x,y,h,c){
  for(let j=0;j<h;j++){
   let u=x+sin(j*.21+x)*2+j*.09
   rect(c,u,y-j,j<h-4?2:1,1)
   if(j%6===1){let d=j%12===1?1:-1;poly(c,u,y-j,u+4*d,y-j-5,u+3*d,y-j-1)}
  }
 }
 for(let x of [0,6,14,17,44,49,56,62])grass(x,99,15+rnd()*25,trench)
 // Alternating links, under tension toward the top right
 for(let j=0;j<5;j++){
  let x=48-j*2,y=j*7-2
  if(j%2===0){
   for(let [c,r] of [[ink,4],[steel,3],[iron,2]])ring(c,x,y,r,2+r)
   path(silver,x-3,y+1,x-3,y-3,x-1,y-5,x+1,y-5)
   line(steel,x-1,y+4,x+1,y+4)
  }
 }
 function link(x,y){
  line(ink,x,y-5,x-3,y+3,4)
  line(steel,x+1,y-5,x-2,y+3,2);line(silver,x+1,y-5,x-2,y+1)
 }
 link(46,5);link(42,19)
 // Cast shank and circular eye
 poly(ink,32,40,43,42,32,101,18,99)
 poly(iron,33,41,41,42,30,100,20,98)
 poly(steel,33,42,38,43,26,98,20,96)
 line(silver,34,44,22,94);line(steel,41,44,31,91)
 for(let r=10;r>=5;r--)ring([ink,steel,steel,iron,iron,ink][10-r],39,36,r)
 path(silver,30,37,30,34,33,29,37,27,42,27,45,29)
 path(frost,31,34,32,31,35,29)
 path(silver,35,40,38,42,42,41,45,38)
 path(steel,40,45,45,43,48,39)
 link(41,28)
 // Stock with capped ends and a brass boss
 poly(ink,14,43,57,53,56,60,12,50)
 poly(iron,15,45,56,54,55,58,14,49)
 line(steel,15,45,55,54,2);line(silver,17,45,55,54)
 function boss(x,y,r){
  oval(ink,x,y,r);oval(bronze,x,y,r-1);oval(gold,x,y-1,r-2)
  line(spark,x-2,y-2,x,y-3);oval(iron,x,y,1);dot(x,y-1,spark)
 }
 boss(14,47,4);boss(55,56,4);boss(35,52,6)
 for(let y of [62,66]){
  let x=y===62?27:26
  line(ink,x,y,x+8,y+2,3);line(bronze,x,y,x+8,y+2,2);line(gold,x,y,x+5,y+1)
 }
 // Broad forged arms tucked behind the sand
 poly(ink,6,75,14,73,16,83,22,90,30,92,41,89,47,83,53,86,47,96,35,102,25,105,13,96,8,87)
 poly(iron,8,76,13,76,15,84,21,91,30,94,42,90,48,84,51,87,45,95,33,101,24,102,14,94,9,85)
 poly(steel,9,76,13,75,15,84,22,91,31,93,42,89,48,84,46,90,36,96,25,98,16,92,11,85)
 path(silver,12,75,15,84,21,91,24,92);path(silver,31,93,41,90,46,86)
 // Flukes and their honed edges
 poly(ink,5,64,20,77,12,76,4,82)
 poly(steel,6,67,17,76,11,74,6,79)
 poly(silver,6,67,11,74,6,79);line(frost,6,68,6,75)
 poly(ink,55,73,56,93,49,86,38,86)
 poly(steel,54,76,54,90,49,84,42,85)
 poly(silver,54,76,49,84,42,85);line(frost,53,76,44,83)
 // Buried crown, gravel and contact shadows
 poly(trench,0,83,8,86,14,94,22,98,36,97,46,95,56,87,64,85,64,128,0,128)
 poly(iron,0,88,8,90,15,95,21,99,35,98,48,94,64,87,64,105,0,114)
 poly(ink,0,105,15,104,26,108,48,100,64,96,64,128,0,128)
 function rock(x,y,r,hi){
  poly(abyss,x-r,y,x-r+2,y-r+2,x+2,y-r,x+r,y-3,x+r,y,x,y+2)
  poly(hi,x-r,y-1,x-r+2,y-r+2,x+2,y-r,x+r,y-3,x+1,y-4,x-3,y)
  line(steel,x-r+2,y-r+2,x+1,y-r)
 }
 for(let [x,y,r] of [[3,94,9],[12,97,6],[17,100,4],[51,98,8],[60,95,10],[39,101,5],[24,102,4],[30,101,3],[10,112,8],[46,111,6],[61,115,12]])rock(x,y,r,blue)
 for(let j=0;j<90;j++){
  let x=rnd()*64,y=98+rnd()*21
  rect(j%4?iron:steel,x,y,j%3?1:2,1)
 }
 // Sediment pushed up over the steel on the loaded side
 poly(abyss,6,95,15,91,22,95,32,96,40,92,46,89,51,88,60,94,48,101,26,104,15,101)
 poly(blue,7,94,13,90,19,92,23,95,30,96,39,92,47,88,51,88,57,92,44,94,36,98,20,99)
 path(steel,8,93,13,90,17,91,22,95,30,96,37,94,46,89,51,88)
 for(let [x,y,r] of [[11,96,5],[18,97,4],[43,95,5],[51,95,8],[57,98,7],[34,99,4]])rock(x,y,r,steel)
 for(let j=0;j<45;j++){
  let x=9+rnd()*40,y=97-Math.abs(27-x)*.35+rnd()*5
  dot(x,y,j%5?iron:silver)
 }
 path(silver,47,89,51,87,53,88);line(silver,8,93,11,91)
 for(let x of [0,3,7,52,58,63])grass(x,118,16+rnd()*17,x%2?weed:sea)
 grass(13,121,17,jade);grass(57,120,26,jade)
 for(let j=0;j<15;j++)oval(j%3?abyss:trench,j*5,122+sin(j)*3,7,4)
 for(let [x,y,r] of [[11,55,2],[14,60,1],[8,40,1],[6,35,2],[51,41,2],[55,35,1],[17,71,1],[21,66,2],[45,71,1]]){
  ring(light,x,y,r);dot(x,y-r,frost);dot(x-1,y-r+1,silver)
 }
},'voyage',{framed:false})
card('helm',1,1,()=>{
 sea(32);for(let j=0;j<8;j++){
 let x=cos(j*tau/8),y=sin(j*tau/8)
 for(let [c,n] of [[K,5],[O,3],[Y,1]])line(c,30,30,30+22*x,30+22*y,n)
 oval(G,32+x*23,32+y*23,2)}
 for(let j=14;j<=19;j++)ring([K,G,O,O,Y,K][j-14],32,32,j)
 for(let j=0;j<8;j++)oval(I,32+16*cos(j*tau/8),32+16*sin(j*tau/8),1)
 brass(32,32,8);oval(D,32,32,3)
})
card('bottle',1,1,()=>{
 const [night,sky,haze,mist,deep,swell,reef,glass,foam,ink,abyss,blue,seaLight]=
  ['101531','18234a','283c68','526893','09233e','124363','19678a','39bcbc','d7fff5','060f25','08162d','103252','4c9ba9'].map(s=>parseInt(s+'ff',16))
 // Moonlight and the far shore
 for(const [y,c] of [[0,night],[8,sky],[15,haze],[20,mist],[23,blue],[30,deep],[38,abyss],[51,ink]])
  rect(c,0,y,64,64-y)
 for(let i=0;i<31;i++)dot(rnd()*64,rnd()*20,i%3?mist:foam)
 oval(foam,13,12,6);oval(sky,16,10,5)
 star(25,10,2,foam);star(36,5,1,I)
 path(haze,0,17,6,17,9,18,18,18);rect(mist,18,16,9,1)
 poly(night,0,23,0,17,6,20,9,22,17,23)
 poly(sky,48,23,58,18,64,20,64,23)
 for(let i=0;i<48;i++){
  let x=rnd()*64,y=24+rnd()*16
  rect(i%3?swell:reef,x,y,rnd()*6+1,1)
 }
 for(const [x,y,w] of [[11,23,6],[9,25,9],[13,26,3],[8,28,6],[12,30,7],[5,32,8],[9,35,4]])
  rect(y<28?seaLight:reef,x,y,w,1)
 const [width,height,pixels]=dims()
 const behind=pixels.slice()
 // Slanted bottle, local coordinates along the glass
 const pt=(u,v)=>{
  v*=.74
  u+=Math.min(2,Math.max(0,(u-16)/3))
  return [27+.94*u+.64*v,35-.64*u+.94*v]
 }
 function shape(c,...points){
  let p=[]
  for(let i=0;i<points.length;i+=2)p.push(...pt(points[i],points[i+1]))
  poly(c,...p)
 }
 const stroke=(c,a,b,d,e)=>line(c,...pt(a,b),...pt(d,e))
 shape(ink,-20,-9,-16,-14,6,-14,12,-12,16,-7,22,-7,23,-9,27,-9,27,-7,32,-7,32,7,27,7,27,9,23,9,22,7,16,7,12,12,6,14,-16,14,-20,9)
 shape(O,26,-5,31,-5,31,5,26,5)
 shape(G,26,-5,31,-5,31,1,26,1)
 stroke(Y,31,-5,31,4);stroke(D,28,-2,29,-2);stroke(O,29,2,30,2)
 shape(reef,-18,-9,-15,-12,8,-12,14,-6,23,-5,23,5,14,6,8,12,-15,12,-18,9)
 shape(glass,-18,-8,-15,-12,8,-12,14,-6,23,-5,23,-2,13,-3,7,-9,-14,-9)
 shape(deep,-16,-6,-13,-9,6,-9,12,-5,14,0,10,7,5,10,-14,10,-16,7)
 shape(T,-15,4,7,-8,11,-5,13,0,8,6,-12,9)
 // Rolled letter with curled ends
 shape(O,-14,-5,8,-6,10,-4,9,7,-13,7)
 shape(Y,-13,-5,8,-5,8,5,-13,5)
 shape(I,-12,-5,7,-5,7,1,-12,1)
 stroke(X,-12,-4,-12,4);stroke(O,7,-5,7,5);stroke(I,9,-4,9,3)
 for(let j=-3;j<=1;j+=2)stroke(L,-10,j,-6,j)
 stroke(R,-3,-6,-3,6)
 oval(D,...pt(-3,1),4);oval(R,...pt(-3,0),3);star(...pt(-3,0),2,Y)
 // Cork collar, twine and reflected rim
 shape(glass,23,-7,26,-7,26,7,23,7)
 stroke(foam,25,-6,25,3);stroke(T,23,1,23,6)
 for(let u of [17,20]){stroke(O,u-1,-6,u,6);stroke(Y,u,-6,u+1,6)}
 stroke(foam,-14,-11,3,-11);stroke(I,-13,-10,-7,-10)
 stroke(glass,-13,11,5,11);stroke(foam,7,11,11,7)
 stroke(M,-17,-7,-17,6);star(...pt(5,-11),4,I)
 // Under the surface, distort the silhouette and shift glass and paper to cool shadows.
 const shadow=new Map([[ink,ink],[foam,seaLight],[glass,reef],[M,reef],[I,seaLight],
  [Y,reef],[X,swell],[O,blue],[R,sky],[L,deep],[D,night],[T,blue],[reef,swell],[deep,abyss]])
 const dry=pixels.slice()
 for(let x=0;x<width;x++){
  const surface=round(41+1.6*sin(x*.21-3)+.7*cos(x*.4))
  for(let y=surface;y<height;y++){
   const i=y*width+x,src=i-round(1.5+sin(y*.92))
   pixels[i]=behind[i]
   if(x>3&&dry[src]!==behind[src])pixels[i]=shadow.get(dry[src])??blue
  }
  dot(x,surface,reef)
  if(x<14||x>33)dot(x,surface+1,swell)
  if(x%14<10)dot(x,surface,glass)
 }
 // Small caps, bubbles and broken reflections
 path(foam,5,40,8,39,11,40,14,40);path(foam,29,41,33,40,38,40,39,39)
 path(seaLight,47,42,51,41,55,40,61,41)
 for(const [x,y,w] of [[1,45,6],[7,47,6],[25,44,9],[35,46,8],[38,44,3],[41,50,7],[49,49,10],[8,55,9],[27,58,9],[57,56,6]])
  rect(y>48?blue:swell,x,y,w,1)
 for(const [x,y,r] of [[7,51,1],[10,54,2],[39,49,1],[44,54,2],[48,57,1],[55,46,1]]){
  ring(swell,x,y,r);dot(x,y-r,seaLight)
 }
 star(39,39,2,foam)
},'voyage',{framed:false})
card('lighthouse',1,2,()=>{
 sea(85,true);poly(Y,31,40,5,27,5,42);poly(I,31,40,5,34,5,39)
 poly(K,5,115,14,91,39,87,59,103,59,123,5,123)
 for(let j=0;j<30;j++){let x=10+rnd()*43;oval([B,N,T][j%3],x,96+Math.abs(32-x)*.6+rnd()*9,6,3)}
 poly(K,24,44,40,44,47,96,17,96)
 for(let j=0;j<48;j++){let r=6+Math.floor(j/8),b=j%20<10;rect(b?I:R,32-r,47+j,r*2,1);rect(b?X:O,32+Math.floor(r*.4),47+j,Math.ceil(r*.6),1)}
 for(let j=0;j<3;j++){rect(N,29,52+j*13,4,7);rect(Y,30,53+j*13,2,4)}
 rect(K,19,44,27,4);rect(G,20,44,25,1);rect(K,23,33,18,11);rect(Y,25,34,14,9);rect(I,29,34,6,9)
 poly(K,20,33,32,21,44,33);poly(R,23,32,32,23,40,32);line(G,32,16,32,23);star(32,15,3)
})
function ship(ghost=false,sunk=false){
 let [W,H]=dims();let h=H*.77,w=W,c=ghost?M:sunk?T:I,b=ghost?V:sunk?N:X
 if(!sunk)sea(Math.floor(h),ghost)
 let x=w/2,y=round(h),k=w/128
 function p(a,d){return [x+a*k,y+d*k]}
 function q(col,...v){poly(col,...v.map((n,i)=>n*k+(i%2?y:x)))}
 function l(col,a,d,e,f,n=1){line(col,...p(a,d),...p(e,f),n)}
 for(let [a,t] of [[-26,-31],[0,-40],[23,-33]]){
 l(K,a,t,a,-6,2);l(G,a,t,a,-6)
 l(K,a,t,-43,-6);l(K,a,t,43,-6)
 q(ghost?M:R,a,t,a-13,t-1,a-9,t+2,a-13,t+4,a,t+3)
 for(let j=0;j<2;j++){
 let d=t+5+j*12,r=8+j*3
 l(K,a-r-2,d,a+r+2,d,2)
 q(b,a-r,d+1,a+r,d+1,a+r-3,d+7,a+r,d+12,a,d+10,a-r-2,d+12,a-r+1,d+7)
 q(c,a-r,d+1,a+r-2,d+1,a+r-5,d+6,a+r-3,d+9,a-r,d+10,a-r+1,d+4)
 l(b,a-r+3,d+3,a-r+2,d+8)
 if(ghost||sunk)q(N,a-5,d+10,a-3,d+5,a-2,d+10)
 if(!a&&!j)star(...p(a,d+6),4*k,ghost?N:R)
 }}
 q(c,25,-27,47,-11,29,-13)
 l(K,32,-7,55,-16,2)
 q(K,-46,-13,-26,-11,-20,-8,29,-8,48,-13,37,0,-32,0)
 q(ghost?T:O,-43,-11,-26,-10,-20,-7,29,-7,44,-11,35,-2,-34,-2)
 l(ghost?M:Y,-41,-10,-20,-6);l(ghost?M:Y,-20,-6,32,-6)
 for(let j=-33;j<36;j+=6)rect(ghost?M:K,...p(j,-5),2*k,2*k)
 if(!sunk)for(let j=0;j<w;j++)rect(j%2?V:c,rnd()*w,h+rnd()*9,7,1)
}
card('galleon',2,1,()=>ship())
const deepSea=require('./voyage_deep_sea.cjs')
card('tempest',2,1,()=>{
 deepSea('tempest',dot)
 // Keep the main fork brighter than the sea spray at native size.
 const flash=0xecfff9ff,ice=0xaffff0ff
 path(flash,214,7,209,14,213,20,213,24,203,33,202,38,194,46,192,52,195,59,193,64,182,74,182,78,177,86)
 line(ice,175,87,180,87)
 line(ice,176,90,178,90)
 for(const [x,y] of [[171,91],[180,92],[174,95],[121,18],[129,26],[140,31],[147,37],[135,54]])dot(x,y,ice)
},'voyage',{framed:false,pixelSize:1})
card('wreck',2,1,()=>{
 deepSea('wreck',dot)
 // Keep the slack rigging and distant fish distinct at stamp scale.
 const ink=0x031125ff
 path(ink,204,34,207,38,211,40,216,40,220,38,224,34,228,26,229,18)
 path(ink,188,63,193,63,198,60,202,53,204,45,204,33)
 line(ink,213,26,213,35)
 line(ink,195,45,195,68)
 for(const [x,y,w] of [[217,74,6],[222,79,5],[229,77,4],[228,83,3],[235,83,5]]){
  line(ink,x,y,x+w,y)
  if(w>3){line(ink,x+1,y-1,x+w-2,y-1);dot(x+w,y-1,ink);dot(x+w,y+1,ink)}
 }
 for(const [x,y] of [[44,42],[65,75],[114,15],[120,48],[130,40],[154,64],[174,31],[195,99],[211,87]]){
  dot(x,y,0x24e8ceff)
 }
},'voyage',{framed:false,pixelSize:1})
card('landfall',2,1,()=>{
 sea(41);poly(T,10,41,43,23,51,30,71,12,97,41);poly(B,38,41,71,12,59,35,89,39)
 poly(M,54,27,71,12,79,21,71,18,65,24,65,21)
 oval(Y,65,43,52,5)
 for(let j=0;j<40;j++)oval([T,V,N][j%3],24+rnd()*77,37+rnd()*4,6,4)
 for(let [x,y] of [[27,19],[93,14],[105,26]]){
 line(D,x-6,42,x,y,3);line(G,x-5,42,x,y)
 for(let d of [-1,1])for(let j of [-7,0,7])poly(T,x,y,x+d*7,y+j-3,x+d*15,y+j+3,x+d*7,y+j)
 oval(O,x,y,2)}
})
require('./voyage_leviathan.cjs')({card,dot,line})
card('kraken',1,1,()=>{
 const [voidBlack,ink,abyss,night,blue,deep,jade,patina,foam,
  shadow,pine,moss,emerald,glow,spring,flash]=
  ['01030a','040916','071126','0b1e35','10314a','104556','126067','178178','37b799',
   '001415','00332a','006341','00a457','11de6b','52ff94','b0ffcb']
  .map(h=>parseInt(h+'ff',16))
 const clamp=(n,l,h)=>Math.min(h,Math.max(l,n))
 // Faint broken shafts behind the creature. No visible surface or seabed.
 const depth=[voidBlack,ink,abyss,night,blue,deep,jade]
 for(let y=0;y<128;y++)for(let x=0;x<128;x++){
  const u=x+y*.36
  const beam=(u>62&&u<77||u>86&&u<90||u>40&&u<45)?1.1:0
  const d=Math.hypot((x-64)*.76,y-56)
  const v=5.45-y*.071-Math.abs(u-69)*.034+beam-.22*Math.max(0,39-d)
  dot(x,y,depth[clamp(Math.floor(v+((x+y)%2)*.17),0,6)])
 }
 for(let j=0;j<128;j++){
  const x=rnd()*128,y=rnd()*124
  if(Math.hypot(x-64,y-56)>33)dot(x,y,j%12===0?patina:y<40?deep:night)
 }
 // A tapered arm follows a cubic centre line. Shade the nearest cross section
 // and twist a black shadow along its underside.
 function arm(nodes,side,phase,far=false){
  const points=[]
  let [x,y,r]=nodes[0],s=0
  for(const [a,b,c,d,e,f,end] of nodes.slice(1)){
   for(let j=0;j<80;j++){
    const t=j/80,u=1-t
    const px=u*u*u*x+3*u*u*t*a+3*u*t*t*c+t*t*t*e
    const py=u*u*u*y+3*u*u*t*b+3*u*t*t*d+t*t*t*f
    const dx=u*u*(a-x)+2*u*t*(c-a)+t*t*(e-c)
    const dy=u*u*(b-y)+2*u*t*(d-b)+t*t*(f-d)
    const length=Math.hypot(dx,dy)||1
    if(points.length)s+=Math.hypot(px-points.at(-1).px,py-points.at(-1).py)
    points.push({px,py,tx:dx/length,ty:dy/length,r:r*u+end*t,s})
   }
   x=e;y=f;r=end
  }
  const distance=new Float32Array(128*128).fill(2)
  const back=far?[voidBlack,ink,ink,abyss,night,blue]:[voidBlack,ink,night,blue,deep,jade,patina,foam]
  for(const {px,py,tx,ty,r,s} of points){
   const w=Math.ceil(r)+1,twist=.22*sin(s*.06+phase)
   for(let v=Math.max(0,round(py)-w);v<=Math.min(127,round(py)+w);v++){
    for(let u=Math.max(0,round(px)-w);u<=Math.min(127,round(px)+w);u++){
     const dx=u-px,dy=v-py,i=v*128+u
     const dist=Math.hypot(dx,dy)/r
     if(dist>1||dist>=distance[i])continue
     distance[i]=dist
     const n=side*(dy*tx-dx*ty)/r,top=side*(ty*.38-tx*.82)
     const ridge=.4*sin(13*n+s*.12)+.16*sin(3*u+5*v)
     const l=1.6+1.7*(1-dist)+top*n*2+ridge
     let c=back[clamp(Math.floor(l),1,back.length-1)]
     if(far){
      if(n<-.61+twist&&n>-.82+twist)c=night
      if(dist>.87&&top*n>.16)c=blue
     }else{
      const shade=n-twist+.07*sin(s*.28+phase)
      if(shade>.04)c=abyss
      if(shade>.23)c=ink
      if(shade>.37)c=voidBlack
      if(shade<-.52&&shade>-.76)c=top<.2?blue:deep
      // Catch a sliver of green light on the edges facing the pupil.
      const d=Math.hypot(u-64,v-55)
      const facing=((64-u)*dx+(55-v)*dy)/(d*r)
      if(dist>.81&&facing>.36)c=d<32?jade:deep
      if(dist>.89||((1-dist)*r<1.1)){
       if(facing>.45)c=d<31?sin(s*.29)>.54?glow:foam:d<42?patina:jade
       else if(top*n>.16)c=top*n>.58?patina:jade
       else if(shade>.4&&sin(s*.09+phase)>.04)c=blue
      }
     }
     if((1-dist)*r<.36&&c!==glow&&c!==foam)c=voidBlack
     if(r<2)c=far?abyss:deep
     dot(u,v,c)
    }
   }
  }
 }
 arm([[-8,39,11],[28,29,25,4,56,11,5],[73,14,60,25,56,21,.6]],1,0,true)
 arm([[136,55,15],[95,65,122,3,90,11,6],[70,16,89,39,64,36,.5]],-1,0,true)
 arm([[51,137,25],[125,92,53,58,44,92,5],[41,107,62,104,57,96,.6]],1,1,true)
 // A single eye below a torn fold. Light is confined to the iris.
 const iris=[shadow,pine,moss,emerald,glow,spring,flash]
 const upper=x=>-15+15*Math.pow(Math.abs(x)/33,1.45)+.7*sin(x*.38)
 const lower=x=>16-16*(x/33)**2+.5*sin(x*.33)
 for(let x=-34;x<=34;x++){
  const top=upper(x),bottom=lower(x)
  for(let y=-25;y<=24;y++){
   const X=64+x,Y=55+y-round(x*.09)
   const r=Math.hypot(x,y),angle=Math.atan2(y,x)
   const edge=Math.min(y-top,bottom-y)
   let c=voidBlack
   if(Math.abs(x)>32||edge< -10+Math.abs(x)*.19)continue
   if(edge>=0){
    c=r>24?ink:r>21?shadow:pine
    if(r<20){
     const fibres=.7*sin(47*angle+r*.19)+.6*sin(103*angle)+.3*sin(22*angle)
     const intensity=6.2+fibres+y*.018-r*.236-Math.max(0,4-edge)*.71
     c=iris[clamp(Math.floor(intensity),0,6)]
     if(r>18)c=pine
    }
    const slit=4.7*Math.max(0,1-(y/16)**2)
    const gap=Math.abs(x)-slit
    if(gap<0)c=voidBlack
    else if(gap<1.3&&edge>1)c=edge<4?spring:flash
    else if(gap<2.6&&edge>2)c=spring
    if(edge<1.2)c=shadow
    // Fade the corners of the eye into the water, under the overlapping folds.
    if(Math.abs(x)>23){
     const fade=(Math.abs(x)-23)*.66-edge+.4*sin(x*2)
     if(fade>0)c=ink
     else if(fade>-1.4)c=shadow
     else if(Math.abs(x)>28)c=voidBlack
    }
   }else if(edge< -2){
    const crease=sin(edge*1.6+.7*sin(x*.5)+.35*sin(y))
    if(crease>.45)c=y<0?night:abyss
    else if(crease>-.4)c=ink
    if(edge>-4&&y>0&&Math.abs(x)<23)c=Math.abs(x)<13?moss:pine
    if(edge>-4&&y<0&&Math.abs(x)<18)c=pine
   }
   dot(X,Y,c)
  }
 }
 line(spring,54,48,56,47);dot(53,50,glow);dot(73,61,spring)
 // Overlap the frame at different depths, leaving the animal's scale uncertain.
 arm([[10,138,16],[-16,92,30,84,31,57,9],[32,39,-5,46,8,19,4],[17,2,33,13,23,20,.4]],-1,2)
 arm([[139,102,23],[83,78,112,60,116,36,11],[121,12,85,10,85,28,5],[86,43,106,31,98,25,.65]],1,1)
 arm([[-14,78,21],[31,85,33,137,73,99,11],[104,68,124,115,96,118,5],[74,121,83,99,95,108,.5]],-1,3)
},'voyage',{framed:false,pixelSize:1})
card('mermaid',1,2,()=>{
 sea(68,true)
 for(let j=0;j<30;j++)oval([B,N,T][j%3],20+rnd()*22,80+rnd()*28,12,6)
 poly(M,32,85,16,81,9,91,11,102,26,112,44,107,55,114,53,102,57,89,43,99,39,104,23,105,17,95)
 poly(T,31,85,13,86,11,96,17,105,29,111,42,106,52,110,49,102,55,95,40,105,21,106,14,96)
 oval(T,28,40,17,25)
 for(let j=0;j<5;j++)for(let y=31;y<76-j*3;y++)rect(j%2?V:T,12+5*j+sin(y/6+j)*5,y,5,1)
 poly(F,26,43,37,42,40,52,35,66,41,75,21,75,29,63,21,49)
 line(S,21,48,16,75,4);line(S,37,47,46,58,4);line(S,46,58,52,48,4)
 oval(V,31,78,12,13);oval(V,24,85,11,8)
 for(let j=0;j<5;j++)for(let x=23;x<38;x+=5)path(M,x,72+j*3,x+2,74+j*3,x+4,72+j*3)
 oval(face,32,34,10,12);poly(V,19,38,20,23,31,17,42,23,44,31,36,25,30,31)
 for(let x of [30,38])path(M,x-1,34,x,35,x+1,35)
 star(22,30,5,Y)
 for(let x of [28,36]){oval(P,x,55,5,4);star(x,54,3,I)}
 oval(M,51,43,6);oval(I,51,43,4);star(49,40,6)
})
card('treasure',1,1,()=>{
 const [ink,abyss,deep,sea,reef,lagoon,ray,mint,pearl,patina,plum,wood,rust,brass,gold,sun,ruby,pink]=
  ['060e20','0a1a34','0e2c49','124360','135876','1b798c','36a5a9','7ee8cd','e7ffeb',
   '268881','342136','663439','985039','c57b3e','ffbf42','fff298','b8224c','ff6671'].map(h=>parseInt(h+'ff',16))
 // Light breaks into shafts and loses colour at depth.
 const water=[abyss,deep,sea,reef,lagoon,ray,0x62cebeff]
 for(let y=0;y<64;y++)for(let x=0;x<64;x++){
  const a=x-.48*y,b=x-.26*y
  let value=4.6-.1*y-.0009*(x-27)**2
  if((a>8&&a<16)||(b>30&&b<34))value+=1.85-y*.036
  if((a>20&&a<22)||(b>40&&b<42)||a<1&&a>-2)value+=.95
  dot(x,y,water[Math.max(0,Math.min(6,Math.floor(value+((x+y)%2)*.13)))])
 }
 for(let i=0;i<68;i++)dot(rnd()*64,rnd()*44,i%7===0?mint:i%2?reef:lagoon)
 for(const [x,y] of [[45,10],[55,14],[52,7]]){
  poly(sea,x-3,y,x,y-1,x+3,y,x,y+1)
  poly(sea,x+2,y,x+4,y-2,x+4,y+2)
 }
 function kelp(x,y,h,c){
  for(let j=0;j<h;j++){
   const a=x+2*sin(j*.23+x)
   rect(c,a,y-j,2,1)
   if(j%6===2){let d=j%12===2?-1:1;poly(c,a,y-j,a+d*4,y-j-5,a+d*3,y-j-1)}
  }
 }
 for(const x of [1,8,13,47,55,61])kelp(x,46,14+rnd()*14,deep)
 poly(ink,0,43,8,41,23,45,47,44,56,41,63,39,63,63,0,63)
 poly(deep,0,44,18,42,42,48,62,42,63,49,38,58,0,53)
 oval(abyss,29,49,26,6);oval(ink,27,49,21,4)
 // Hinged, curved lid. Warm reflected light inside, cool tarnish outside.
 poly(ink,14,14,18,11,45,14,51,18,54,23,54,31,19,30)
 poly(wood,16,14,19,12,45,15,50,19,52,25,51,30,20,29)
 poly(plum,16,15,45,18,49,30,20,28)
 poly(wood,19,21,46,24,48,30,21,29)
 poly(rust,20,25,46,26,48,30,21,29)
 line(brass,17,13,44,16,2);line(sun,18,13,44,16)
 line(ink,19,18,44,21)
 for(let [x,y] of [[15,14],[43,17]]){
  line(ink,x,y,x+4,y+12,4);line(brass,x+1,y,x+5,y+12,2)
  line(mint,x+1,y,x+2,y+5);dot(x+2,y+2,pearl)
 }
 path(patina,46,16,50,19,53,24,53,29)
 rect(ink,28,13,7,5);rect(brass,29,14,5,3);line(gold,29,14,33,14);rect(plum,30,15,3,1)
 // Receding side and front planks.
 poly(ink,9,32,19,26,53,29,53,45,42,52,11,49)
 poly(plum,42,36,51,31,51,44,42,49)
 poly(wood,12,35,40,37,40,49,12,47)
 for(let y of [38,42,46]){
  line(plum,12,y,40,y+2);line(rust,13,y+1,35,y+3)
  line(ink,42,y+2,51,y-3)
 }
 for(let x of [12,35]){
  const y=x===12?34:36
  rect(ink,x,y,6,14);rect(rust,x+1,y,4,13);rect(brass,x+1,y,2,12)
  rect(patina,x+1,y+10,3,2)
  for(let d of [5,10])dot(x+2,y+d,gold)
 }
 rect(patina,49,33,2,12);line(reef,42,49,50,44)
 path(patina,16,15,19,15,20,17,23,17)
 line(reef,18,16,18,19);dot(21,18,lagoon)
 // Coins and a faceted garnet in the open chest.
 function coin(x,y){
  oval(rust,x,y+1,2,1);oval(gold,x,y,2,1);line(sun,x-1,y-1,x+1,y-1)
 }
 poly(brass,11,32,21,25,31,22,45,28,51,30,40,36)
 for(const [x,y] of [[31,23],[26,24],[35,25],[22,26],[29,26],[38,27],[19,28],[24,28],[33,28],[43,29],[27,29],[40,30],[16,30],[21,31],[30,31],[35,31],[46,31],[14,32],[25,33],[39,33],[30,34],[35,34]])coin(x,y)
 poly(ruby,18,29,21,26,25,26,28,29,23,34)
 poly(pink,18,29,21,26,23,26,21,29,23,33)
 line(sun,21,26,25,26);dot(20,28,pearl)
 poly(ink,9,32,41,35,53,28,54,32,41,39,9,36)
 line(brass,10,33,40,36,2);line(gold,10,33,40,36)
 line(patina,41,36,52,30,2);line(mint,42,35,52,29)
 // Brass clasp and keyhole
 rect(ink,22,34,10,8);oval(ink,27,41,4,3)
 rect(brass,23,35,8,6);oval(brass,27,40,3)
 rect(gold,24,36,6,4);line(sun,24,36,29,36)
 oval(ink,27,38,1);rect(ink,27,39,1,2);line(ink,26,41,28,41)
 // Pearl necklace cascading over the lip.
 for(const [x,y] of [[45,27],[43,29],[42,32],[42,35],[42,38],[41,41],[39,43],[36,43],[34,41],[33,38],[33,35],[34,32]]){
  oval(reef,x,y,1);line(mint,x-1,y,x,y);dot(x,y-1,pearl)
 }
 star(30,22,4,sun);star(30,22,2,pearl);star(17,30,2,pearl);star(40,28,3,sun)
 // Sand drifts obscure the base, with a trail of dropped coins.
 poly(abyss,0,48,11,46,22,50,35,50,43,48,51,46,63,46,63,56,36,60,0,56)
 path(sea,5,47,11,46,22,50,36,50,45,48,51,46,59,47)
 for(let i=0;i<65;i++)rect(i%3?deep:sea,rnd()*64,50+rnd()*10,rnd()*2,1)
 // Silt bank and encrusted corners break the straight plank edges.
 poly(deep,4,48,10,44,14,44,17,47,23,49,26,51,11,52)
 poly(sea,6,47,10,44,14,44,17,47,22,49,12,47)
 poly(deep,32,51,41,47,46,47,51,42,57,44,59,49,47,52)
 path(reef,35,50,42,47,46,47,51,42,54,43)
 for(let [x,y] of [[10,44],[15,45],[19,48],[43,47],[49,44],[53,43],[32,50]]){
  oval(abyss,x,y+1,2,1);line(reef,x-1,y,x+1,y);dot(x-1,y,lagoon)
 }
 path(patina,13,44,12,40,10,38);path(reef,14,44,15,42,15,39)
 path(patina,48,45,50,41,49,37,51,35)
 for(let [x,y] of [[16,49],[20,51],[23,52],[34,52],[41,50],[39,52],[29,55]])coin(x,y)
 for(let x of [2,6,55,61])kelp(x,60,10+rnd()*18,x%2?reef:patina)
 // Fan coral, partly hidden by the foreground.
 for(let pts of [[53,56,51,51,51,45],[51,51,48,49,48,46],[51,49,54,47,54,44],[48,48,46,47,46,45]]){
  path(plum,...pts.map((n,i)=>i%2?n:n-1));path(ruby,...pts)
  dot(pts[4],pts[5],pink)
 }
 for(let j=0;j<15;j++)oval(j%2?ink:deep,j*5,63+sin(j)*3,6,4)
 for(let [x,y,r] of [[9,27,1],[6,22,2],[10,17,1],[26,9,1],[22,6,2],[55,26,1],[58,20,2],[47,12,1]]){
  ring(lagoon,x,y,r);dot(x,y-r,pearl);dot(x-1,y-r+1,mint)
 }
},'voyage',{framed:false})
card('ghost_ship',3,2,()=>ship(true))
card('ghost_captain',1,2,()=>crew(5))
sheet('voyage')


})
