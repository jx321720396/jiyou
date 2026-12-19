// Square portraits of the four crew members in action.
require('./stamp_pixel.cjs')(({rnd,rect,dot,line,oval,ring,path,poly,star,card,cos,sin,tau})=>{
const [black,ink,night,navy,sea,blue,sky,teal,mint,white,cream,gold,brass,rust,leather,red,flame,peach]=
 ['000000','080a19','10152b','232348','204465','3c6589','82b8cb','198787','74ead2','fffbe2','ffe2a4','ffbb53','b66a31','6a3031','381c30','ba2035','f14c2c','ff9860'].map(x=>parseInt(x+'ff',16))
const hex=c=>parseInt(c+'ff',16)
function scene(id,palette,x,y,r,draw){
 card(id+'_square',1,1,()=>{
  const bands=palette.split(' ').map(hex)
  for(let j=0;j<128;j++)for(let i=0;i<128;i++){
   const d=Math.hypot(.74*(i-x),j-y)
   dot(i,j,bands[Math.min(bands.length-1,Math.floor(d/13))])
  }
  for(let j=0;j<50;j++)dot(rnd()*125,rnd()*45,j%4?blue:cream)
  if(r)oval(cream,x,y,r)
  for(let j=0;j<13;j++){
   let u=rnd()*128,v=rnd()*55+15
   rect(bands[Math.max(1,Math.min(bands.length-1,Math.floor(Math.hypot(.74*(u-x),v-y)/13)))],u,v,rnd()*20,1)
  }
  for(let j=91;j<128;j++)rect([blue,sea,navy,night,ink][Math.floor((j-91)/8)],0,j,128,1)
  for(let j=0;j<120;j++){
   let u=rnd()*128,v=rnd()*33+92
   rect(Math.abs(u-x)<r*.8&&v<107?gold:v>107?sea:sky,u,v,rnd()*8,1)
  }
  draw()
 },'voyage',{framed:false,pixelSize:1})
}
function rivet(x,y,r){
 oval(ink,x,y,r+1);oval(brass,x,y,r);oval(gold,x,y-1,r-1);dot(x-1,y-1,white);dot(x,y,leather)
}
function sailboat(x,y,c){
 poly(c,x-14,y,x+14,y-2,x+9,y+3,x-8,y+3)
 line(c,x,y,x,y-24)
 poly(c,x-2,y-21,x-3,y-3,x-13,y-3)
 poly(c,x+2,y-18,x+2,y-4,x+10,y-5)
 poly(c,x,y-24,x+9,y-24,x,y-21)
}
// Filled curves for fabric, braids and the saber edge.
function curve(x,y,...p){
 const pts=[x,y]
 for(let i=0;i<p.length;i+=6){
  const [a,b,c,d,e,f]=p.slice(i,i+6)
  for(let j=1;j<=24;j++){
   let t=j/24,u=1-t
   pts.push(Math.round(u*u*u*x+3*u*u*t*a+3*u*t*t*c+t*t*t*e),
            Math.round(u*u*u*y+3*u*u*t*b+3*u*t*t*d+t*t*t*f))
  }
  x=e;y=f
 }
 return pts
}
const fill=(c,...p)=>poly(c,...curve(...p)),stroke=(c,...p)=>path(c,...curve(...p))
scene('navigator','c0f5da 75dacf 379fa6 246f87 1e507c 233760 151d42 0c1030',67,66,0,()=>{
 // A star sight through a brass sextant.
 oval(mint,69,67,29);oval(hex('3996a9'),64,63,27)
 for(let i=0;i<42;i++)dot(4+rnd()*120,rnd()*34,sky)
 path(blue,70,21,80,10,90,17,104,11,115,20,111,31)
 for(let [x,y] of [[80,10],[90,17],[104,11],[111,31],[22,14],[63,22],[9,31]])star(x,y,2,white)
 star(115,20,7,gold);star(115,20,4,white)
 poly(sea,128,74,121,76,112,84,105,84,91,91,127,91)
 sailboat(106,96,night)
 for(let y=92;y<113;y+=3)rect(teal,58+rnd()*9,y,8+rnd()*8,1)
 // Windswept hair and braid, face tilted to the sight.
 poly(black,0,127,0,94,13,82,29,74,29,64,16,51,19,34,34,25,46,30,52,39,52,46,59,51,54,53,56,56,55,58,56,62,53,65,42,65,42,72,54,83,69,127)
 fill(black,27,42,9,38,13,61,0,56,9,70,18,57,24,52,20,62,9,64,3,62,18,76,35,60,27,42)
 stroke(navy,28,48,17,43,16,62,5,60)
 for(let j=0;j<9;j++){
  const x=28-j*2+sin(j*2)*2,y=56+j*5
  oval(black,x,y,6,6);path(sea,x-4,y-3,x-1,y+1,x+3,y+2)
  path(navy,x+4,y-1,x+1,y+2,x-1,y+3)
 }
 // A knotted silk headscarf and a gold star brooch.
 fill(ink,13,45,12,22,44,12,51,35,45,38,22,39,13,45)
 fill(teal,14,40,18,23,37,22,46,28,26,26,22,39,14,40)
 poly(sea,12,43,31,34,49,30,52,36,34,38,16,48)
 path(mint,14,41,32,33,47,31);path(gold,20,46,37,38,51,36)
 star(35,36,5,brass);star(35,36,3,cream)
 ring(gold,31,57,3,4);dot(31,61,white)
 path(teal,43,65,52,65,55,63)
 // Collar and coat.
 path(blue,13,60,5,54,3,50)
 path(teal,11,74,19,69,21,65)
 poly(ink,6,127,19,89,17,72,36,78,46,90,49,81,58,90,67,127)
 path(teal,17,72,35,77,50,93,46,75);line(mint,43,67,47,76)
 path(sea,8,112,20,91,31,88);line(brass,19,77,34,82)
 poly(navy,0,115,12,98,29,92,13,102,9,110,16,108,0,127)
 // Index bearing above the scale, horizon mirror at the right.
 const pt=(a,r)=>[72+r*cos(a),32+r*sin(a)]
 for(let a=.50;a<1.87;a+=.009){
  line(ink,...pt(a,38),...pt(a,47))
  line(brass,...pt(a,40),...pt(a,45))
  dot(...pt(a,45),gold)
 }
 for(let j=0;j<=24;j++){const a=.50+j*.056;line(j%4?leather:cream,...pt(a,j%4?43:40),...pt(a,45))}
 for(const a of [.50,1.05,1.86]){
  let [x,y]=pt(a,41)
  line(ink,70,30,x-2,y-2,5);line(brass,71,31,x-1,y-1,3)
  line(gold,71,31,x-1,y-1)
 }
 line(ink,49,42,86,29,6);line(brass,50,43,86,30,3);line(cream,52,43,86,30)
 line(black,57,38,60,46,3);line(gold,58,38,61,46)
 line(ink,82,27,87,37,4);line(gold,83,27,88,37)
 line(ink,98,39,95,48,5);line(gold,99,40,96,48)
 rivet(72,32,5);rivet(98,52,3);star(104,60,3,white)
 // Hand closed around the lower grip, elbow below it.
 poly(black,20,91,30,85,44,91,60,105,71,87,71,77,74,71,78,69,84,74,83,81,79,86,73,108,66,119,58,122,40,113,25,106)
 path(gold,61,104,69,91,71,84,71,77,75,71,78,70)
 line(rust,76,73,82,77);line(rust,75,76,81,80)
 path(teal,25,87,39,89,57,103)
 poly(night,68,86,81,90,73,110,62,117,60,102)
 line(gold,68,86,81,90);line(teal,67,89,80,93)
 path(sea,27,107,49,119,63,124)
})
scene('sailor','fff1ae ffd775 ffad56 f58348 ca5751 7d4867 404678 202b52',73,57,0,()=>{
 const ocean=hex('126580'),spray=hex('63c9d1'),canvas=hex('efaf66')
 // The light behind the line is clear of rigging.
 oval(cream,73,59,27);oval(white,73,59,23)
 for(let [x,y,w,c] of [[0,16,24,navy],[35,14,21,hex('884267')],[64,23,14,flame],[96,47,32,peach],[107,49,21,gold],[0,57,15,peach],[88,67,24,gold]])rect(c,x,y,w,1)
 for(let [x,y] of [[77,19],[68,12],[87,12]])path(night,x-4,y-1,x-1,y,x,y+2,x+2,y-1,x+5,y-2)
 // Billowing canvas at the edge of the frame.
 fill(leather,0,0,9,0,21,0,34,0,13,23,22,46,0,64)
 fill(canvas,0,0,10,0,22,0,31,0,9,26,22,38,0,59)
 fill(cream,0,0,8,0,16,0,24,0,12,9,14,30,0,42)
 line(ink,12,0,0,62,2);line(brass,17,0,4,54)
 line(navy,116,0,127,65);line(navy,122,0,127,36)
 poly(sea,91,90,105,84,113,84,121,77,127,75,127,92)
 poly(navy,99,92,113,88,119,85,127,85,127,93)
 for(let i=0;i<4;i++){
  let y=93+i*9
  fill(i%2?sea:ocean,58,y+5,87,y+7,100,y-6,127,y-2,127,y+7,84,y+18,58,y+15)
  stroke(i===1?cream:spray,59,y+5,87,y+7,104,y-6,127,y-2)
 }
 path(cream,98,100,108,97,114,97,120,94,127,94);line(sky,110,109,123,106)
 for(let j=0;j<24;j++)dot(92+rnd()*34,91+rnd()*25,j%2?mint:sky)
 // Profile with the chin raised and ribbons flying back.
 poly(black,0,127,0,88,11,80,25,72,27,60,19,51,17,39,28,29,45,27,
  51,33,54,42,63,46,58,49,60,51,59,53,61,57,59,60,49,64,53,78,59,127)
 fill(black,23,44,16,53,7,48,2,54,12,52,14,61,24,55)
 poly(black,31,46,18,56,12,56,16,59,13,63,22,60,20,65,29,63)
 path(peach,61,57,59,60,50,64)
 // Soft white cap, blue tally and a small embroidered anchor.
 fill(ink,12,43,1,23,33,12,51,21,63,31,30,42,12,43)
 fill(sky,13,39,4,25,34,13,50,22,54,28,24,39,13,39)
 fill(white,12,34,11,25,33,14,48,22,36,22,23,32,12,34)
 stroke(cream,15,29,24,21,33,21,40,21)
 poly(navy,11,38,27,31,51,25,55,32,32,40,17,47)
 path(ink,11,38,26,31,51,25);line(blue,17,42,27,38);dot(27,37,white)
 path(cream,16,45,30,39,54,31)
 poly(black,18,46,52,32,63,30,56,35,30,43)
 poly(night,15,41,0,40,6,44,0,47,19,45)
 ring(gold,38,31,1);line(gold,38,32,40,36);path(gold,36,35,39,37,42,33)
 // Far arm: upper arm level, elbow braced against the pull.
 poly(black,39,72,58,70,69,60,78,46,89,36,94,33,97,38,85,53,78,69,57,87,40,86)
 path(cream,59,69,69,60,78,46,89,36)
 poly(night,49,72,68,61,80,70,66,83,51,91)
 poly(sky,65,63,70,58,82,67,79,72)
 line(cream,70,58,81,66,2);line(blue,65,64,76,72)
 // Halyard. The same slope sets both knuckle positions and the rope twist.
 const rope=y=>Math.round(107-.35*y)
 for(let y=0;y<128;y++){
  let x=rope(y)
  rect(ink,x-3,y,7,1);rect(rust,x-2,y,5,1)
  for(let dx=-2;dx<=2;dx++){
   let strand=(y+dx+6)%6
   dot(x+dx,y,strand===0?leather:dx===-2?gold:dx<1?brass:rust)
  }
 }
 function grip(y){
  const x=rope(y)
  poly(black,x-9,y+6,x-7,y-3,x-4,y-7,x,y-9,x+6,y-6,x+7,y-4,x+5,y+4,x+1,y+8,x-6,y+10)
  path(cream,x-7,y-3,x-4,y-7,x,y-9,x+5,y-6)
  for(let j=0;j<3;j++){
   let a=x+6-j,b=y-4+j*4
   path(brass,a,b,a-2,b-2,a-5,b-2)
   line(rust,a-5,b-2,a-7,b)
  }
  path(rust,x-6,y,x-3,y-4,x+1,y-2);path(brass,x-6,y-3,x-4,y-5,x-2,y-5)
 }
 grip(32)
 // Loose red scarf, striped sleeve and lower hand.
 poly(leather,20,63,39,71,51,67,54,73,36,84,13,77,0,80,0,67)
 fill(red,0,61,16,58,25,81,51,67,33,87,21,65,0,72)
 path(flame,0,61,9,61,25,70,33,72,48,68)
 poly(red,28,74,16,71,0,76,0,85,9,79,24,80,31,77)
 line(peach,7,76,15,74)
 poly(black,13,93,22,78,36,79,54,96,64,89,74,80,81,86,74,98,56,114,45,115,20,106)
 path(canvas,57,95,64,88,74,80)
 grip(77)
 fill(night,1,105,14,68,37,74,54,95,33,108,23,109,1,105)
 poly(night,18,103,37,91,50,97,60,88,75,102,56,118,43,116)
 path(blue,4,97,13,84,22,80,32,81,47,93)
 path(blue,24,108,39,111,54,116,66,108)
 poly(sky,56,91,61,86,76,99,72,105)
 line(cream,61,86,75,98,2);line(blue,56,92,70,104)
 line(navy,58,93,69,102)
 path(blue,9,97,22,104,35,108,49,111)
 for(let i=0;i<3;i++){
  const x=18+6*i,y=87+4*i
  line(i===0?blue:sky,x,y+11,x+8,y,2)
 }
 path(sea,8,110,19,115,41,118,20,120,7,126)
})
scene('pirate','ffb95e ff8440 e84e32 b72931 82203b 481936 27142c 141329',75,59,0,()=>{
 const wine=hex('78142a'),blood=hex('d52a2a'),silver=hex('c3e4eb')
 // Smoke beyond the rail. A clear wedge of sky separates the face and blade.
 oval(gold,74,59,26);oval(cream,74,59,24)
 for(let [x,y,w,c] of [[0,12,39,leather],[26,14,26,wine],[78,21,34,red],[90,23,32,flame],
  [59,32,24,peach],[0,49,19,flame],[83,69,24,gold],[59,78,24,peach]])rect(c,x,y,w,1)
 poly(wine,127,38,120,41,122,46,114,48,110,55,121,56,105,62,128,65)
 poly(leather,127,61,115,64,111,71,117,77,96,86,128,90)
 poly(night,127,71,113,77,114,82,94,91,127,92)
 for(let j=0;j<43;j++){
  let x=rnd()*128,y=14+rnd()*77
  if(x>99||x<25||y<30)line(j%2?peach:gold,x,y,x+1,y-1)
 }
 for(let y=91;y<128;y++){
  rect(y<95?leather:y<102?navy:night,0,y,128,1)
  for(let j=0;j<4;j++)rect(y<99?rust:navy,rnd()*124,y,1+rnd()*9,1)
 }
 for(let y=91;y<102;y+=3)rect(flame,108+rnd()*8,y,4+rnd()*8,1)
 // Broad, low brow, hooked nose, swept hair and forked beard.
 poly(black,0,127,0,85,21,72,23,55,16,42,21,30,47,25,59,36,
  60,47,67,54,62,55,63,58,62,61,64,65,61,73,60,70,54,78,54,74,49,79,46,77,55,92,62,127)
 fill(black,22,34,21,53,14,57,0,54,5,62,17,61,23,57)
 poly(black,29,43,19,57,6,64,13,65,4,71,21,69,18,75,33,63)
 stroke(navy,5,68,21,64,17,60,27,55)
 poly(black,43,57,53,60,59,57,64,58,67,57,65,60,61,61,52,62)
 path(rust,55,63,59,63,62,62)
 path(leather,40,62,48,71,54,72,50,69)
 for(let j=0;j<4;j++)oval(black,53-j,75+j*3,2,3)
 rect(brass,49,79,5,3);line(gold,50,79,53,79)
 // Knotted bandanna blowing away from the cutlass.
 fill(leather,13,44,8,15,44,6,57,23,62,28,64,37,62,42)
 fill(blood,15,40,12,16,44,8,57,25,60,30,62,35,61,39)
 fill(flame,18,31,24,13,51,10,59,30,44,14,32,21,18,31)
 fill(wine,14,36,25,24,49,23,59,31,39,28,30,34,14,36)
 path(rust,16,41,35,35,48,35,61,40)
 path(peach,20,39,35,34,49,34,60,38)
 fill(red,16,38,10,32,3,21,0,24,4,36,7,40,15,43)
 poly(blood,17,40,0,40,5,44,0,51,14,47,20,43)
 oval(wine,16,40,6);oval(red,16,39,5);line(flame,13,36,18,39,2)
 // Faded skull pin, stitched patch and hoop earring.
 oval(cream,40,27,5,4);rect(cream,37,29,7,4)
 rect(leather,37,26,2,3);rect(leather,41,26,2,3)
 dot(40,29,leather);dot(39,32,red);dot(41,32,red)
 path(brass,21,47,35,44,53,42);line(leather,23,48,50,43,2)
 poly(navy,46,42,56,40,60,43,58,50,53,52,48,49)
 path(rust,46,42,48,48,53,51,58,49)
 line(blue,48,43,55,42);dot(48,44,brass)
 ring(brass,29,55,4,6);ring(gold,29,55,3,5);line(white,26,56,27,58)
 for(let j=0;j<4;j++)oval(black,22-j,58+j*4,3,3)
 rect(brass,17,66,6,2);line(gold,17,66,21,66)
 // Folded collar, weathered coat, baldric and cuff.
 poly(ink,0,67,30,75,53,101,8,90)
 path(red,1,67,29,74,45,91);line(peach,16,71,29,74)
 path(leather,2,72,23,78,43,95)
 poly(night,0,91,13,83,36,92,22,90,0,106)
 poly(leather,0,102,31,82,38,87,0,116)
 line(rust,0,103,32,83)
 poly(black,4,114,19,94,37,95,48,102,66,90,78,103,53,123,22,124)
 path(navy,6,106,21,94,37,98,47,106,60,97)
 poly(leather,49,98,60,89,73,108,60,118)
 line(red,50,98,61,115,2);line(brass,59,92,70,107,2)
 for(let j=0;j<3;j++)rivet(54+j*3,99+j*4,1)
 // Broad curved blade, chased fuller and clipped point.
 fill(ink,73,80,87,66,114,38,114,11,126,42,106,69,88,91)
 fill(sky,76,80,94,60,111,44,115,20,120,44,103,69,87,88)
 fill(white,83,85,103,61,115,42,115,20,121,47,102,69,87,88)
 stroke(ink,88,91,106,70,122,48,114,11)
 stroke(white,87,89,105,68,121,48,114,16)
 stroke(blue,79,80,98,61,110,48,113,33)
 stroke(silver,82,81,93,70,104,56,111,41)
 star(112,52,5,white);star(97,72,2,cream)
 // Guard and pommel are centred on the same diagonal as the curled fingers.
 line(ink,63,109,79,82,6);line(rust,65,110,81,83,3)
 stroke(ink,65,113,92,119,100,95,93,90)
 stroke(brass,65,112,91,116,99,94,92,89)
 stroke(gold,66,111,91,114,98,94,91,90)
 line(ink,68,74,94,87,6);line(brass,70,76,95,89,3);line(cream,71,76,95,88)
 rivet(70,76,2);rivet(94,89,3);rivet(82,82,5);rivet(65,112,4)
 oval(red,82,82,2);dot(82,81,cream)
 poly(black,61,97,68,95,74,87,78,87,85,91,85,95,80,103,76,105,68,102,65,105)
 path(gold,66,95,72,89,76,87,84,91)
 for(let j=0;j<3;j++){
  let x=84-2*j,y=94+4*j
  path(rust,x,y,x-3,y-2,x-6,y-2)
  dot(x,y,peach)
 }
})
scene('musketeer','ffdf90 f9aa62 d56c4e 955367 573d68 33365a 182545 10152b',82,67,23,()=>{
 // A gust across the deck, with space around the firing line.
 for(let j=0;j<3;j++)line(navy,15+j*14,0,2+j*4,70)
 for(let j=0;j<15;j++)line(navy,0,77+j*2,12,76+j*2)
 poly(navy,127,72,119,78,114,77,106,83,94,88,87,91,127,92)
 for(let [x,y] of [[115,40],[124,34],[119,58],[110,51]]){
  oval(hex('cd7961'),x,y,11,8);oval(peach,x+1,y-3,10,8)
 }
 for(let i=0;i<20;i++){let x=108+rnd()*19,y=23+rnd()*47;line(cream,x,y,x+1,y-2)}
 // Shoulder, head and high sweeping plume.
 poly(black,0,127,0,81,26,67,16,55,21,32,44,29,51,36,53,48,60,53,55,56,56,60,54,65,43,67,45,77,60,113,63,127)
 poly(ink,21,42,8,54,0,54,9,59,3,65,17,65,14,72,28,63)
 poly(black,3,44,15,38,19,21,24,17,42,20,50,36,74,40,64,44,40,44,21,47)
 poly(navy,16,36,20,22,26,19,44,23,27,22,22,33)
 poly(leather,18,31,46,32,49,37,17,36)
 path(gold,11,44,25,42,52,41,71,40)
 line(brass,18,35,47,36)
 fill(sky,22,38,11,24,18,21,6,8,29,12,36,20,22,38)
 poly(cream,8,9,21,13,28,20,24,19,29,24,26,28,17,16)
 path(white,8,9,17,14,23,23,22,36)
 for(let j=0;j<4;j++)line(blue,21,25+j*3,15,21+j*3)
 rivet(22,36,5);star(22,35,2,white)
 line(cream,44,49,51,48);rect(black,47,48,2,2)
 poly(red,0,60,16,67,31,61,43,70,32,74,0,69)
 path(flame,3,62,18,67,25,64)
 // Forearm beneath the stock and ruffled shirt cuff.
 poly(black,35,87,57,92,78,64,85,67,73,94,62,106,47,105)
 poly(navy,55,94,68,79,80,87,66,102,61,105)
 poly(sky,69,81,72,74,76,78,77,76,82,82,79,87)
 path(white,69,80,72,75,76,79,77,77,81,82)
 // Flintlock. Sight line passes just below the cheek.
 poly(ink,10,82,40,66,65,59,98,48,104,56,68,72,52,76,43,89,16,98)
 poly(rust,12,85,34,74,65,64,104,53,65,70,52,74,42,84,14,95)
 line(brass,14,86,37,75,2);line(ink,13,82,17,98,4)
 line(black,47,61,107,43,7);line(blue,48,62,107,44,4);line(cream,48,62,107,44)
 line(ink,108,41,111,51,3);line(brass,107,42,110,51)
 for(let x of [65,94])line(brass,x,55-(x-65)*.3,x+3,66-(x-65)*.3,2)
 path(ink,57,64,60,57,57,54,60,51,65,51,65,54,61,54,64,60,62,65)
 rivet(59,66,4);ring(gold,57,77,6,5)
 poly(black,76,68,74,61,76,59,82,58,88,61,87,68,81,75,76,73)
 for(let j=0;j<3;j++)line(rust,77+j*3,60-j,79+j*3,64-j)
 poly(black,8,96,35,86,46,76,45,71,49,68,54,69,58,73,55,76,52,74,53,80,37,103,14,116)
 path(brass,45,75,46,71,50,69,55,70,58,73)
 poly(ink,0,95,26,86,43,79,50,92,35,110,0,127)
 line(brass,37,82,47,95,2);line(gold,42,79,51,90)
 path(navy,5,108,25,98,31,100,17,114)
 path(rust,45,75,49,71,53,72,56,75);line(brass,16,88,28,84)
 line(sky,31,84,32,88)
 poly(flame,111,46,126,34,119,44,127,46,119,50,123,57,111,50)
 poly(cream,110,46,121,41,116,46,126,47,112,50)
 star(113,47,5,white)
})
})
