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
scene('sailor','fff5c2 ffde85 fba757 d8753f b14d48 7e444f 3a3857 232441',75,64,24,()=>{
 // Broad square sail to port. Only the shrouds cross the open sky.
 fill(hex('ca6041'),0,0,18,0,35,0,53,0,24,26,23,54,0,91)
 fill(cream,0,0,10,0,28,0,43,0,17,22,25,48,0,71)
 path(peach,0,59,12,35,16,22,32,0)
 line(ink,12,0,0,98,4);line(brass,17,0,3,100)
 for(let j=0;j<2;j++)line(night,106+j*14,0,121+j*14,84,2)
 for(let j=0;j<7;j++)line(night,107+2*j,10+12*j,124+2*j,7+12*j)
 for(let [x,y] of [[68,22],[78,16],[62,14]])path(ink,x-4,y-2,x,y,x+4,y-3)
 sailboat(102,95,ink)
 for(let j=0;j<3;j++)path(sky,73+j*11,115-j*3,80+j*11,112-j*3,90+j*11,114-j*3)
 // Body leans away from the line. A cap and loose scarf catch the wind.
 poly(black,0,128,0,90,10,80,25,71,25,58,19,51,21,35,35,26,45,29,53,38,56,45,64,48,60,52,62,54,61,56,64,60,62,63,49,68,50,78,53,91,46,128)
 poly(black,23,46,14,49,18,51,13,55,19,54,18,60,23,57,28,62,36,54)
 fill(ink,14,43,9,25,36,13,49,25,57,33,29,39,14,43)
 fill(sky,15,38,12,26,35,17,48,25,35,27,20,38,15,38)
 fill(white,15,34,18,24,32,20,43,23,33,24,20,30,15,34)
 poly(navy,12,40,50,26,54,32,18,47)
 poly(ink,16,44,51,29,64,26,56,34,22,48)
 line(cream,23,42,54,31)
 path(gold,61,63,50,68,51,73)
 poly(leather,18,62,32,70,49,65,53,72,31,81,16,76,0,72,0,63)
 poly(red,0,60,16,65,30,72,48,66,48,70,31,77,13,70,0,70)
 path(flame,0,60,14,64,31,71,46,66)
 poly(red,26,74,13,76,1,85,14,81,28,79)
 // Far hand below the raised arm. The visible forearm crosses the water.
 poly(black,30,96,52,92,65,98,74,84,81,85,75,106,69,111,43,108)
 poly(navy,50,92,63,98,68,93,77,99,73,108,64,111,48,106)
 line(cream,66,94,76,98,2)
 // Laid rope with winding highlights.
 line(ink,103,-3,60,130,6);line(rust,104,-3,61,130,4)
 line(gold,104,-3,61,130)
 for(let j=0;j<26;j++)line(brass,103-j*1.62,5*j,107-j*1.62,5*j+2)
 poly(black,72,89,74,79,79,73,83,73,88,77,84,86,79,91)
 path(gold,74,80,79,73,83,73,88,77)
 for(let k=0;k<3;k++)line(rust,80-k,76+3*k,87-k,79+3*k)
 // The higher hand leads the pull.
 poly(black,4,94,16,79,32,78,43,84,58,72,81,52,88,42,89,35,92,29,96,28,102,32,99,42,95,46,79,69,54,99,40,111,19,116)
 path(cream,58,72,81,52,88,42,89,35,92,29,96,28,102,32)
 for(let k=0;k<3;k++)line(rust,94-k,31+4*k,101-k,34+4*k)
 poly(night,16,81,28,77,42,83,61,68,75,80,53,101,33,117,20,122)
 path(blue,5,94,12,84,24,77,36,79,43,83,61,68)
 poly(sky,59,69,64,64,79,75,74,81)
 line(cream,64,64,78,75,2);line(navy,60,70,74,81)
 path(sea,8,117,27,112,46,96,28,116,10,126)
 line(cream,29,93,39,101,2);line(blue,26,97,35,105,2)
})
scene('pirate','ffde95 ffa345 f06434 c4322b 952133 671b36 351632 140f24',75,63,24,()=>{
 // Fire and smoke on the horizon.
 poly(leather,126,70,119,72,115,79,107,80,102,86,82,91,127,91)
 sailboat(100,94,ink)
 poly(red,115,91,106,86,107,77,111,83,111,75,113,80,117,69,116,81,123,74,121,90)
 poly(gold,110,90,108,84,113,87,116,80,117,86,122,83,120,90)
 for(let j=0;j<60;j++){
  let x=rnd()*125,y=38+rnd()*73
  line(j%3?flame:gold,x,y,x+1,y-1)
 }
 path(leather,0,34,40,12,61,0);line(ink,5,0,15,85,2)
 // Ragged hair, tied red bandanna and eye patch.
 poly(black,0,127,0,86,14,76,28,67,24,56,16,49,17,32,26,21,44,19,56,25,62,38,61,48,68,55,63,56,65,60,63,62,64,68,59,71,53,70,56,82,73,114,74,128)
 poly(black,20,40,12,56,6,59,15,58,11,68,19,66,16,73,31,64,38,51)
 stroke(navy,22,47,22,60,10,70,4,67)
 fill(leather,14,43,10,14,47,5,58,27,64,33,65,38,64,41)
 fill(red,15,40,12,18,43,7,57,27,60,31,61,34,62,39)
 fill(flame,21,32,28,17,51,12,60,33,50,23,34,21,21,32)
 path(leather,17,36,36,31,55,32,62,37)
 path(peach,20,40,37,36,55,37,64,41)
 poly(red,18,38,4,29,0,24,0,36,12,44,0,44,0,51,20,44)
 oval(ink,17,42,6);oval(red,17,41,5);line(flame,14,38,19,37,2)
 line(hex('704052'),32,51,59,40,2)
 oval(navy,54,46,6,5);path(rust,49,45,51,49,56,50,59,47)
 ring(gold,30,56,4,6);line(white,27,57,29,60)
 // Windblown beard and braid.
 poly(black,43,59,54,61,62,57,66,59,71,58,68,62,64,63,65,70,58,79,57,75,53,81,45,71)
 path(leather,50,63,57,60,64,60)
 path(rust,58,64,61,65,65,64)
 for(let j=0;j<4;j++)oval(black,54-j,75+j*3,3,3)
 rect(gold,49,82,6,2)
 // Tall collar and tattered coat
 poly(ink,4,66,34,73,54,99,31,92)
 path(flame,5,66,32,73,44,84);path(red,12,71,28,76,48,98)
 poly(night,0,90,18,81,37,92,18,88,0,102)
 poly(black,0,102,22,89,49,103,74,91,80,98,69,108,50,121,16,122)
 path(rust,19,89,30,91,47,102,66,94)
 line(brass,58,95,68,108,2);line(red,55,97,65,111)
 for(let j=0;j<3;j++)rivet(47+j*4,111-j*3,1)
 // Swept cutlass with a bright cutting edge and a basket hilt.
 fill(ink,75,85,87,70,112,43,119,14,122,48,106,70,87,92)
 fill(sky,78,85,96,65,113,42,118,21,117,52,104,67,86,89)
 fill(white,84,87,107,61,116,42,118,20,119,48,106,69,86,89)
 stroke(cream,88,87,105,72,121,44,119,18)
 stroke(blue,82,83,94,69,107,54,114,34)
 star(105,61,5,white)
 line(black,64,109,79,82,6);line(brass,66,110,81,85,2)
 path(ink,70,80,93,92,89,103,78,112,66,113)
 path(gold,70,79,95,92,90,103,80,111,66,112)
 line(ink,68,77,94,90,5);line(brass,69,78,94,91,3);line(cream,71,78,95,90)
 rivet(81,85,5);rivet(67,112,4)
 poly(black,69,95,74,89,78,89,84,93,81,101,77,104,71,103,67,100)
 path(peach,75,89,78,89,84,93);line(rust,75,93,83,97);line(rust,73,97,81,101)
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
