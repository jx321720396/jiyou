// At the helm. The two captains share a stance, but sail in different light.
require('./stamp_pixel.cjs')(({rnd,rect,dot,line,oval,ring,path,poly,star,card,cos,sin,tau})=>{
function atHelm(ghost){
 const [black,ink,dark,shade,sea,haze,glow,fire,gold,sun,white,wood,brass,red]=
  (ghost?['000000','050b18','091727','102941','135071','157a88','20b7ae','55dfc8','94ffdc','afffec','dcfffb','164854','238a87','178985']:
  ['000000','08091b','11132d','252449','40416c','9d4661','e65a49','ff914f','ffcb66','fff19e','fffbd9','522236','b75b2e','b32432']).map(c=>parseInt(c+'ff',16))
 const bands=[dark,shade,sea,haze,glow,fire,gold]
 for(let y=0;y<84;y++)for(let x=0;x<128;x++){
  const d=Math.hypot(x-81,(y-75)*1.25)
  dot(x,y,bands[Math.max(0,Math.floor(6.95-d/14))])
 }
 for(let i=0;i<40;i++)dot(rnd()*128,rnd()*24,i%4?sea:gold)
 for(let [x,y,w,c] of [[0,18,37,shade],[45,16,32,shade],[78,18,28,sea],[68,21,17,haze],
   [94,27,34,haze],[107,26,21,sea],[83,31,29,glow],[101,36,22,fire],[0,53,35,fire],[5,58,14,gold]])rect(c,x,y,w,1)
 oval(sun,82,65,25);oval(white,82,65,23)
 rect(gold,99,57,26,1);rect(sun,92,59,24,1)
 if(ghost){
  // A torn moon behind the fog. Long-wrecked rigging hangs below it.
  oval(gold,85,60,29);oval(white,85,59,27)
  oval(sun,95,52,5,3);oval(sun,103,58,3,4);oval(sun,88,41,3,2)
  rect(fire,94,46,34,1);rect(gold,98,48,28,2)
  rect(sun,64,57,14,1)
  poly(haze,127,38,115,42,120,43,103,45,127,45)
  for(let x of [13,92,114]){
   const y=x===92?17:24
   star(x,y,3,gold);dot(x,y,white)
  }
  path(haze,2,14,9,21,13,33,18,39)
  for(let i=0;i<48;i++)dot(rnd()*128,rnd()*76,i%2?fire:gold)
 }else{
  for(let [x,y] of [[86,35],[97,28],[108,42]])path(dark,x-5,y-1,x-2,y-1,x,y+1,x+2,y-2,x+5,y-3)
 }
 poly(haze,127,61,120,63,115,69,106,71,101,78,85,83,127,84)
 poly(shade,127,70,115,72,111,79,93,84,127,84)
 for(let [y,c] of [[84,haze],[88,sea],[94,shade],[106,dark]])rect(c,0,y,128,128-y)
 for(let j=0;j<90;j++){
  let x=45+rnd()*83,y=84+rnd()*29
  rect(Math.abs(x-80)<14&&y<95?fire:y<91?glow:sea,x,y,rnd()*9,1)
 }
 // Taut shrouds and the trailing edge of the mainsail.
 poly(dark,0,0,13,0,7,37,0,51)
 line(ink,21,0,1,81,2);line(ink,31,0,8,75)
 line(dark,127,22,109,82);line(dark,127,43,118,82)
 for(let j=0;j<5;j++)line(dark,117-j*2,54+j*6,126-j*2,53+j*6)
 if(ghost){
  // Trailing fog and a tattered ensign.
  poly(wood,127,14,104,22,114,22,96,28,113,26,108,31,123,28)
  path(glow,124,15,109,21,120,20,101,26)
  line(ink,125,4,114,88)
  for(let [x,y,w] of [[0,52,15],[96,78,25],[110,80,18],[98,83,20],[49,74,25]])rect(glow,x,y,w,1)
 }
 // A coat caught in the wind. The face remains a single black shape.
 poly(black,0,127,0,84,12,76,26,69,31,56,46,52,46,66,55,69,62,89,64,127)
 poly(black,21,37,51,35,54,40,54,48,61,55,55,56,56,59,54,60,55,64,53,66,45,65,29,60,18,56)
 poly(black,26,46,18,58,10,62,3,60,10,65,22,63,29,57,21,65,35,61)
 path(black,23,55,14,59,9,58,6,55)
 poly(black,8,26,24,31,32,21,41,18,50,20,58,30,76,23,71,34,56,43,24,49,16,43)
 poly(dark,13,30,25,34,34,23,42,20,34,28,27,39)
 path(brass,14,29,25,32,32,24,40,19,48,20)
 path(gold,58,30,67,27,75,23)
 path(wood,23,47,46,43,61,39,71,32)
 line(gold,51,42,61,39);line(wood,28,46,39,44)
 // Plume and cockade.
 poly(ink,29,39,16,31,19,31,8,20,13,22,5,11,16,15,24,22,22,22,28,29)
 poly(red,27,36,14,23,18,25,8,14,17,17,23,23,20,22,26,28)
 path(glow,10,15,20,23,26,33)
 oval(black,28,37,4);ring(brass,28,37,3);star(28,37,2,gold)
 if(ghost){
  // A split brim, cold flame and a single light beneath the hat.
  poly(ink,55,31,74,22,68,31,75,29,65,38,73,35,66,40,54,43)
  path(fire,57,30,74,22,68,31,74,30)
  path(glow,58,41,67,38,64,40,71,37)
  poly(dark,43,22,39,29,44,27,42,36,48,27,44,29)
  poly(fire,24,32,11,22,14,22,6,11,13,15,20,16,15,9,28,17,31,24,24,21,31,35)
  poly(glow,23,33,12,25,16,26,9,16,20,22,17,17,27,22,24,23,28,33)
  path(white,10,15,21,22,19,19,25,22,29,32)
  line(white,17,30,25,35)
  poly(haze,33,47,42,45,50,47,53,50,44,50,41,48)
  poly(fire,39,48,47,47,45,46,53,47,51,50,48,50)
  line(white,48,48,52,47,2);star(50,48,3,white)
  path(glow,48,48,42,46,35,49,30,48)
  path(fire,45,65,53,66,55,63)
  path(sun,55,56,60,55,57,52)
  // Loose locks drifting past the collar.
  poly(haze,33,50,24,50,18,55,6,53,12,56,3,57,14,61,26,55)
  path(gold,30,50,23,51,18,56,10,54)
  path(fire,22,58,12,61,4,58)
  poly(glow,25,59,16,65,4,62,9,66,16,68)
  for(const x of [11,17,25])dot(x,50+x%4,gold)
 }
 // Neckcloth, raised collar, and a restrained gold fringe.
 poly(wood,34,65,15,70,5,68,0,66,0,76,17,77,9,81,24,76,45,73)
 poly(red,33,66,12,72,0,68,10,75,19,74)
 line(glow,24,68,33,65)
 poly(black,26,80,14,62,37,66,48,82)
 path(brass,16,63,36,67,45,77)
 path(fire,46,66,53,69,57,78)
 poly(dark,0,95,19,79,36,80,6,91,0,110)
 poly(ink,16,83,39,78,55,88,23,87)
 path(brass,13,83,23,78,35,77,43,80)
 path(gold,24,78,35,77,40,79)
 for(let j=0;j<8;j++)line(j%3?wood:brass,16+j*3,84-j*.4,13+j*3,92-j*.6)
 poly(dark,0,117,17,100,8,116,13,113,2,127,0,127)
 if(ghost){
  // Torn epaulette and ribbons of light on the windward side.
  poly(shade,3,99,11,86,8,103,17,97,10,111,13,110,1,120,0,110)
  poly(haze,0,116,6,100,7,106,16,93,9,110,11,109)
  path(fire,4,109,4,104,10,94,8,101,14,94)
  path(fire,1,84,12,77,8,81,23,74,31,76)
  path(glow,45,72,55,82,48,81,62,90)
  poly(glow,0,123,19,111,33,110,22,114,31,115,4,126)
  path(gold,6,123,20,115,16,118,38,109)
 }
 // Wheel seen at an angle, with carved handles and metal ferrules.
 const point=(a,r)=>[105+.82*r*cos(a),106+r*sin(a)]
 function shaft(c,a,r,s,w){
  for(let i=-.5;i<=.5;i+=.15){
   const dx=-sin(a)*w*i,dy=cos(a)*w*i
   const [x,y]=point(a,r),[u,v]=point(a,s)
   line(c,x+dx,y+dy,u+dx,v+dy)
  }
 }
 for(let i=0;i<8;i++){
  const a=tau*i/8-.48
  shaft(black,a,0,47,6);shaft(wood,a,4,45,4);shaft(brass,a,11,28,1)
  oval(black,...point(a,47),4);oval(wood,...point(a,47),3)
  shaft(brass,a,39,47,1);shaft(gold,a,37,38,5)
 }
 for(let r=29;r<=36;r+=.5)ring(r<30||r>35?black:r<31?brass:r>34?gold:wood,105,106,.82*r,r)
 for(let i=0;i<8;i++)oval(gold,...point(tau*i/8-.48,32),1)
 oval(black,105,106,10,11);oval(brass,105,106,8,9);oval(wood,105,106,7,8)
 ring(gold,105,106,5,6);oval(black,105,106,3)
 // The handle projects above the fist so the grip reads at 1x.
 const top=tau*6/8-.48
 shaft(black,top,40,55,5);shaft(wood,top,40,55,3)
 oval(black,...point(top,56),3,4);oval(brass,...point(top,56),2,3)
 shaft(gold,top,51,52,4);dot(82,55,sun)
 // Hands close around the top and port grips.
 poly(ink,50,79,63,87,81,65,88,70,68,98,50,101)
 poly(black,78,73,80,66,79,61,81,58,84,59,87,61,89,66,86,72,83,74)
 path(fire,80,61,81,58,84,59,87,62);line(wood,83,61,87,64);line(wood,82,64,86,67)
 poly(black,20,91,37,83,51,94,67,86,71,94,55,111,42,113,25,105)
 poly(black,61,90,64,83,67,80,71,81,75,85,74,91,69,95)
 path(gold,63,86,66,81,69,81,72,83)
 line(wood,67,84,72,87);line(wood,67,87,72,90)
 poly(ink,31,88,48,99,62,90,50,104,45,105)
 path(brass,38,83,51,94,60,89)
 path(brass,57,89,63,97,66,98)
 line(gold,60,87,66,96)
 for(let x of [50,54])oval(brass,x,104-(x-50),1)
 if(ghost){
  for(let j=0;j<3;j++){
   line(fire,81,j*3+59,86,62+j*3)
   line(glow,66,82+j*3,72,85+j*3)
  }
  star(104,72,4,white);star(87,96,2,gold)
  path(glow,37,121,51,118,66,109,60,116,72,113)
  for(let [x,y] of [[27,99],[45,115],[66,78],[5,88],[60,18]])star(x,y,2,sun)
 }
}
card('captain_square',1,1,()=>atHelm(false),'voyage',{framed:false,pixelSize:1})
card('ghost_captain_square',1,1,()=>atHelm(true),'voyage',{framed:false,pixelSize:1})
})
