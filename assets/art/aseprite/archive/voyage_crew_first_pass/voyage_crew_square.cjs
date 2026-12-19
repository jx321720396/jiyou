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
scene('navigator','84e7d4 53c5c5 238496 1d5e86 244472 20325b 191e44 131430 0a1022',58,57,0,()=>{
 // A star sight. The arc is centred on the index bearing.
 const az=gold
 oval(mint,54,56,27);oval(teal,47,52,25)
 poly(navy,128,74,120,72,111,81,104,81,90,91,127,91)
 path(blue,70,19,81,12,88,19,104,17,108,30)
 for(let [x,y] of [[70,19],[81,12],[88,19],[108,30],[28,13],[13,29]])star(x,y,2,white)
 star(104,17,7,cream);star(104,17,3,white)
 for(let j=0;j<15;j++)dot(60+j*3,47-j*2,sky)
 sailboat(111,99,ink)
 // Profile turned to the stars, high ponytail split into two braids.
 poly(black,0,127,0,94,11,80,25,72,28,61,16,53,15,42,21,33,33,30,44,33,49,39,50,46,56,49,52,53,54,55,53,57,55,61,52,64,42,65,42,72,59,92,71,127)
 poly(black,22,45,9,48,2,60,0,87,8,70,17,67,26,55)
 for(let j=0;j<8;j++){
  const x=22-j*2+2*sin(j*2),y=58+j*5
  oval(black,x,y,5,6);path(sea,x-4,y-3,x-2,y,x+2,y+2)
 }
 poly(night,12,44,14,31,27,24,45,25,50,31,44,36,24,43)
 poly(black,13,43,18,34,36,33,44,34,58,31,50,37,17,48)
 path(teal,13,39,26,32,42,31,49,29)
 path(gold,21,44,43,36,57,31);star(38,34,4,az)
 ring(gold,31,57,2,4);dot(31,61,white)
 poly(ink,16,79,16,66,34,72,51,92,33,84,20,102)
 path(teal,16,66,35,73,46,84);path(mint,43,70,51,80,57,98)
 poly(night,0,112,9,87,31,80,17,92,20,97,9,101)
 // Brass sextant and sighting tube.
 const pt=(a,r)=>[69+r*cos(a),39+r*sin(a)]
 for(let a=-.27;a<1.37;a+=.011){
  line(ink,...pt(a,28),...pt(a,36))
  line(brass,...pt(a,30),...pt(a,34))
  dot(...pt(a,34),gold)
 }
 for(let j=0;j<=16;j++){let a=-.26+.10*j;line(j%4?leather:cream,...pt(a,j%4?32:30),...pt(a,34))}
 for(let a of [-.24,.52,1.34]){
  line(ink,67,37,...pt(a,31),4);line(brass,68,38,...pt(a,31),2)
  line(gold,68,38,...pt(a,31))
 }
 line(black,51,42,79,23,6);line(brass,52,43,80,24,3);line(cream,52,43,80,24)
 line(ink,77,22,83,30,3);line(gold,78,22,84,30)
 rivet(69,39,5);rivet(88,52,3)
 // An upturned wrist steadies the scale.
 poly(black,24,86,46,99,62,104,78,80,79,70,83,63,87,64,91,69,88,77,84,80,74,111,66,121,51,117,27,103)
 path(cream,79,70,83,63,86,64);line(rust,84,67,89,70)
 path(teal,28,84,46,98,60,103,71,88)
 line(gold,72,84,84,88);line(teal,71,87,83,91)
 poly(sea,29,110,58,120,45,120,57,127,43,127)
})
scene('sailor','fff3b8 ffcc70 e89448 c3613d 9d4849 644262 364266 1b294a 121630',78,65,21,()=>{
 // Sail belly, mast, shrouds and ratlines above a distant ship.
 poly(leather,0,0,67,0,43,22,32,52,34,73,0,102)
 poly(hex('e19e5e'),0,0,57,0,39,21,28,47,30,69,0,83)
 poly(cream,0,0,43,0,27,20,16,31,10,51,0,61)
 path(brass,0,73,22,55,29,29,42,9)
 line(night,5,0,1,121,9);line(rust,17,0,3,103,2)
 sailboat(107,91,navy)
 for(let j=0;j<4;j++)line(ink,89+j*18,0,115+j*27,110,2)
 for(let j=0;j<7;j++)line(night,90+4*j,7+15*j,128,2+14*j)
 // A taut halyard, with one hand high and the other pulling down.
 line(ink,101,0,40,127,5);line(brass,103,0,42,127,2)
 for(let j=0;j<22;j++)line(leather,100-j*3,4+j*6,105-j*3,5+j*6)
 poly(black,0,127,0,108,9,93,28,75,35,62,36,52,26,43,29,31,44,26,52,28,59,34,61,39,67,41,63,46,65,49,67,54,65,57,53,61,53,70,57,93,47,127)
 // Loose neckerchief and round cap.
 poly(ink,23,39,23,29,30,22,47,19,56,22,59,29,52,33,31,45)
 poly(hex('c3b5a0'),24,34,26,26,35,21,51,20,57,24,58,28,37,35)
 poly(white,26,27,37,22,52,21,43,26)
 poly(black,24,37,58,26,68,24,60,30,50,35,30,43)
 line(blue,27,38,55,29,2);line(cream,42,32,61,26)
 poly(ink,30,41,27,51,21,56,29,55,34,50,35,57,43,47)
 poly(red,29,57,41,64,53,59,50,67,35,74,17,65,2,63,14,59,29,63)
 path(flame,3,62,16,59,35,66,48,63)
 // Braced shoulders and rolled sleeves.
 poly(black,41,71,58,57,77,39,84,28,85,21,90,17,96,21,94,28,90,30,85,46,67,70,54,82)
 path(cream,68,48,78,38,84,27,85,21,89,18)
 line(rust,89,21,95,24);line(rust,88,24,93,27)
 poly(ink,59,54,73,41,87,49,77,64)
 line(sky,72,42,86,50,2);line(blue,69,46,83,54,2)
 poly(navy,9,93,24,75,39,72,23,82,20,92,7,106)
 poly(black,22,81,39,74,50,92,66,80,69,69,74,65,80,69,79,77,74,81,69,94,52,109,37,108)
 path(gold,61,84,66,80,69,70,74,66);line(rust,72,69,79,72)
 poly(ink,22,83,43,74,51,90,37,108,21,93)
 line(cream,31,98,47,84,3);line(sky,35,102,51,87,2)
 path(blue,13,98,25,109,40,113,23,113,14,122)
})
scene('pirate','ffe7a3 ffad55 f16438 c63432 932240 541e40 341731 1b1430 0d1122',49,61,24,()=>{
 // A cutlass raised across the afterglow.
 sailboat(15,93,night)
 for(let j=0;j<38;j++){
  let x=rnd()*125,y=53+rnd()*58
  line(j%2?flame:gold,x,y,x+1,y-2)
 }
 poly(black,128,128,128,76,104,65,101,53,109,44,112,31,102,22,86,22,75,31,72,41,65,47,70,49,69,54,66,60,70,63,72,70,79,69,76,80,58,105,48,128)
 poly(black,70,56,61,56,70,51,78,54,82,52,78,57)
 poly(ink,106,33,118,47,114,56,126,61,108,59,112,66,100,60)
 // Knotted red kerchief and a single hoop.
 poly(leather,70,35,73,24,84,16,100,17,111,22,113,32,126,22,128,33,113,37,127,41,127,51,110,40,82,34)
 poly(red,70,34,75,23,88,17,101,19,108,24,111,34,86,31)
 poly(flame,73,29,79,21,89,18,98,20,83,22)
 path(peach,71,33,90,31,104,34)
 poly(red,110,34,122,29,128,20,128,31,116,36,128,42,128,47,114,39)
 oval(red,110,35,4);line(flame,107,34,111,32)
 line(hex('603444'),75,35,99,47,2);oval(night,81,39,5,4);line(rust,78,36,84,37)
 ring(gold,98,53,3,5);dot(96,55,white)
 path(rust,78,58,73,59,70,58)
 // Turned collar and sword arm.
 poly(ink,122,54,93,70,81,97,121,80)
 path(red,120,55,92,69,81,93)
 poly(black,117,77,98,80,84,94,69,95,53,88,50,85,43,85,41,91,45,97,53,98,71,114,94,114)
 path(rust,95,87,84,95,70,96,57,90)
 line(brass,60,91,54,101,2);line(red,63,94,58,105,2)
 poly(night,125,94,104,114,91,116,112,116,108,127,125,115)
 // Swept steel blade with a notched back and basket hilt.
 poly(ink,11,10,17,26,30,47,31,51,34,52,47,79,38,84,23,60,14,41,10,23)
 poly(sky,12,15,17,30,43,79,39,81,23,59,14,38)
 poly(white,12,14,18,32,33,62,40,77,27,59,18,42)
 path(cream,12,15,13,29,18,45,28,65,38,80)
 line(black,38,77,56,106,5);line(brass,43,86,54,104,2)
 oval(ink,58,108,5);rivet(58,108,3)
 path(ink,44,80,32,84,33,98,43,105,55,105)
 path(gold,46,79,32,85,34,97,43,103,54,105)
 line(ink,31,85,53,74,5);line(brass,32,86,54,75,3);line(gold,32,86,53,75)
 rivet(42,81,4);star(24,54,5,white)
 poly(black,40,91,44,86,49,85,54,89,53,97,49,100,45,99)
 path(rust,41,90,45,88,51,86);line(rust,45,94,49,92)
})
scene('musketeer','f2dda6 f49e54 bb5750 784768 42416a 253761 162446 11162d',37,59,21,()=>{
 // Powder smoke is lit from the left.
 for(let [x,y,r] of [[4,49,17],[17,50,12],[6,60,13],[22,45,9],[7,30,12]]){
  oval(hex('c98775'),x,y,r);oval(peach,x-4,y+3,r-2)
 }
 for(let j=0;j<30;j++)dot(rnd()*54,rnd()*70,cream)
 for(let j=0;j<4;j++)line(navy,75+j*17,0,114+j*20,81)
 // Broad felt hat and long curving plume.
 poly(black,127,128,128,64,106,53,107,41,95,33,78,42,77,50,70,56,75,58,74,62,77,69,86,70,86,81,61,98,48,128)
 poly(black,50,44,74,39,78,23,83,19,99,23,107,38,126,41,114,46,87,47,65,47)
 poly(night,70,40,77,38,82,22,94,23,87,25,83,35)
 path(brass,57,43,75,42,100,42,117,43)
 line(rust,77,35,103,37,3);line(gold,78,35,102,37)
 poly(cream,98,36,99,24,108,14,120,10,115,15,126,14,115,21,111,21,117,23,106,26)
 poly(sky,100,32,109,18,121,14,112,20,106,23)
 line(white,99,33,112,16)
 rivet(101,36,4)
 poly(ink,106,46,113,54,124,55,118,59,126,65,108,60,97,51)
 poly(black,76,59,70,60,67,57,69,62,79,63,84,59)
 path(gold,77,51,81,50,84,52)
 poly(red,98,61,117,60,126,67,115,66,119,69,107,70,86,76)
 line(flame,101,61,118,61)
 // Aiming along a flintlock, stock planted against the shoulder.
 poly(black,96,84,78,103,58,90,36,61,35,56,42,54,49,66,84,88)
 poly(night,52,79,61,75,77,93,89,94,73,106)
 line(brass,48,79,58,72,3);line(gold,48,78,57,71)
 poly(ink,117,79,85,73,72,60,21,40,19,49,71,72,74,80,86,81,111,96)
 poly(rust,111,88,79,76,66,65,23,48,72,65,84,78,110,83)
 line(ink,16,37,78,60,6);line(blue,17,38,78,61,3);line(cream,17,38,78,61)
 line(ink,18,35,14,45,3);line(gold,19,36,16,45)
 for(let x of [27,54])line(brass,x,40+(x-27)*.37,x-4,49+(x-27)*.37,2)
 path(ink,62,57,66,53,63,48,59,49,60,53,63,54,59,59)
 rivet(66,62,3);ring(gold,70,73,6,5)
 poly(black,92,89,75,79,72,72,76,68,81,72,88,82,111,91,122,111,90,108)
 poly(black,36,62,32,53,34,48,37,49,40,54,46,55,49,63,44,69)
 line(rust,39,52,36,57);line(brass,43,54,40,60)
 poly(navy,121,80,103,75,108,82,97,80,123,97)
 path(brass,126,81,97,72,115,82)
 poly(cream,16,41,4,30,10,40,0,38,3,46,14,43)
 star(13,40,7,white)
})
})
