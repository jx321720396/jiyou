// A pearl in the current. Native-resolution pixel art for the square stamp.
require('./stamp_pixel.cjs')(({rnd,sin,cos,dot,line,oval,ring,path,poly,star,card})=>{
card('mermaid_square',1,1,()=>{
 const [black,ink,night,navy,deep,blue,sea,jade,foam,ice,white,plum,violet,lilac,rose,peach,gold,light]=
  ['040a1a','09102a','0e1c3d','113259','114968','126383','158a96','21b5ab','62e3c7','acf8d6','efffe6',
   '282050','493779','8765ae','df92a7','ffbe93','ffdf88','fffbcc'].map(c=>parseInt(c+'ff',16))
 // Draw ribbons with shared cubic edges. No smoothing or intermediate colours.
 function curve(x,y,...p){
  const pts=[x,y]
  for(let i=0;i<p.length;i+=6){
   let [a,b,c,d,e,f]=p.slice(i,i+6)
   for(let j=1;j<=24;j++){
    const t=j/24,u=1-t
    pts.push(Math.round(u*u*u*x+3*u*u*t*a+3*u*t*t*c+t*t*t*e),
             Math.round(u*u*u*y+3*u*u*t*b+3*u*t*t*d+t*t*t*f))
   }
   x=e;y=f
  }
  return pts
 }
 const fill=(c,...p)=>poly(c,...curve(...p))
 const stroke=(c,...p)=>path(c,...curve(...p))
 // A band of sunlight, falling diagonally behind the profile.
 const water=[black,ink,night,navy,deep,blue,sea,jade,foam,ice]
 for(let y=0;y<128;y++)for(let x=0;x<128;x++){
  const a=x+.48*y
  let v=8.2-y*.054-Math.abs(a-93)*.071
  if(a>76&&a<93||a>111&&a<116||a>49&&a<55)v+=1.35-y*.009
  if(a>65&&a<68||a>99&&a<101)v+=.75
  const glow=Math.max(0,4.8-Math.hypot(x-87,y-39)*.19)
  v+=glow+((x+y)%2)*.12
  dot(x,y,water[Math.min(9,Math.max(0,Math.floor(v)))])
 }
 for(let j=0;j<185;j++){
  const x=rnd()*128,y=rnd()*120
  dot(x,y,j%7===0?foam:y<54?sea:deep)
 }
 for(let [x,y] of [[16,20],[32,12],[111,26],[105,16],[102,29]]){
  poly(deep,x-4,y,x,y-1,x+4,y,x,y+1)
  poly(deep,x+3,y,x+6,y-2,x+6,y+2)
 }
 // Reef silhouettes and strands of kelp.
 function kelp(x,y,h,s,c){
  fill(c,x,y,x-7*s,y-h*.24,x+9*s,y-h*.64,x+2*s,y-h,
       x+17*s,y-h*.6,x-1*s,y-h*.45,x+6*s,y)
 }
 for(let side of [-1,1])for(let i=0;i<12;i++){
  let x=side<0?i*3:127-i*3
  kelp(x,129,12+(12-i)*rnd()*4,side,i%3?ink:night)
 }
 for(let i=0;i<20;i++)oval(black,i*7,129+sin(i)*4,10,7)
 // A long, slowly sinking fall of hair, with shorter locks caught in the current.
 fill(ink,69,26,63,6,46,13,37,26,27,41,12,25,7,45,
      16,34,21,46,29,42,4,51,22,69,8,76,
      26,75,21,56,34,54,23,63,32,73,18,83,
      39,77,28,58,46,50,53,46,59,41,62,32)
 fill(deep,61,17,40,13,45,34,23,34,15,34,11,37,9,41,
      23,33,28,52,51,27)
 fill(sea,59,16,40,12,42,34,22,34,43,40,45,19,59,16)
 stroke(foam,22,34,43,34,40,13,54,15)
 stroke(jade,8,42,19,23,29,49,45,26)
 fill(navy,49,29,40,46,12,38,15,62,16,71,10,74,8,76,
      28,68,13,59,35,49,40,47,47,42,49,29)
 fill(deep,45,36,33,51,13,43,15,65,18,49,42,51,45,36)
 stroke(sea,50,28,41,48,7,39,15,65)
 stroke(blue,39,47,12,55,29,67,10,75)
 fill(navy,53,35,24,56,37,68,18,83,37,76,29,58,49,49)
 stroke(blue,48,41,22,57,38,71,18,83)
 stroke(sea,44,45,23,59,31,71,21,79)
 stroke(deep,36,58,31,67,40,68,30,77)
 // Split, translucent flukes. Both attach to the narrow end of the tail.
 fill(blue,94,93,93,80,75,89,76,69,83,78,99,65,97,89)
 fill(sea,94,91,90,83,76,84,76,69,82,81,98,70,97,89)
 fill(jade,95,88,92,76,84,85,76,69,82,80,94,72,95,88)
 stroke(ice,95,90,92,75,83,86,76,69)
 stroke(foam,96,83,93,69,85,77,80,71)
 stroke(blue,90,87,78,85,74,78,74,74)
 fill(blue,94,94,97,63,112,79,117,49,124,79,105,93,94,94)
 fill(sea,95,92,102,71,118,80,117,49,121,79,107,87,95,92)
 fill(jade,95,91,102,66,115,79,117,49,121,76,103,75,95,91)
 fill(foam,95,91,99,65,113,78,117,49,116,77,103,70,95,91)
 stroke(ice,95,91,99,65,113,78,117,49)
 stroke(jade,97,91,106,79,118,85,119,61)
 stroke(foam,99,90,104,84,114,86,117,76)
 stroke(sea,98,92,115,89,120,80,120,71)
 // Swept tail. Only the lit edge carries distinct scales.
 fill(ink,44,60,23,79,27,110,59,114,77,117,92,104,98,86,
      86,97,72,105,59,94,46,83,57,78,57,64)
 fill(deep,45,63,19,96,52,122,80,107,90,100,92,95,96,89,
      77,109,51,103,49,86,48,76,56,73,56,65)
 fill(sea,53,65,29,90,52,115,80,104,88,100,92,95,95,90,
      78,109,44,99,51,78,53,73,56,70,56,65)
 stroke(jade,42,67,22,101,58,127,86,102)
 stroke(foam,56,65,56,78,42,80,59,95,75,109,91,95,96,88)
 stroke(ice,55,69,52,79,47,79,53,88)
 for(let [x,y] of [[44,68],[49,69],[41,72],[46,73],[51,73],[40,76],[44,77],[49,77],[43,81],[47,82],[43,86],[49,92],[56,98],[66,102],[75,103],[85,100]]){
  path(x<44?blue:jade,x-2,y,x,y+2,x+2,y)
  dot(x+1,y+1,x>45?ice:foam)
 }
 // The far arm reaches behind the pearl, with fingers supporting its right edge.
 fill(night,56,45,64,43,71,50,76,49,81,48,87,47,91,46,
      94,49,83,53,76,55,69,55,63,52,56,51)
 stroke(sea,58,45,66,44,71,51,76,49)
 path(foam,76,49,83,48,91,46)
 poly(night,87,49,91,45,93,44,96,39,97,40,96,45,92,49,89,50)
 path(night,90,46,93,40,93,38)
 path(ice,89,46,92,44,93,41)
 path(light,94,44,96,40);path(jade,92,49,96,45,97,42)
 // Shoulder, high collar and the shadow of the dress.
 fill(ink,54,32,57,46,46,42,44,51,45,56,48,56,40,69,
      46,66,49,72,56,68,55,60,65,61,65,55,65,50,57,48,61,36)
 fill(plum,47,51,48,61,42,64,43,67,49,67,55,64,61,56)
 fill(violet,47,51,52,53,55,58,52,61)
 poly(violet,55,61,60,53,65,54,61,58)
 stroke(violet,45,48,43,55,49,60,44,63)
 path(lilac,47,51,53,56,55,60,60,55,64,54)
 stroke(foam,58,44,59,49,70,53,62,58)
 path(gold,42,65,51,68,56,65);star(51,68,2,light)
 // Near elbow sits lower, leaving a strip of lit water between the arms.
 fill(ink,47,46,56,42,58,57,67,61,72,60,76,53,80,49,
      85,50,75,65,68,68,61,69,44,53,47,46)
 stroke(sea,48,45,58,44,58,56,67,61)
 stroke(foam,67,61,72,60,76,53,80,49)
 stroke(navy,49,53,54,59,61,66,67,66)
 poly(ink,78,53,80,48,78,45,78,40,80,42,82,45,85,46,90,45,88,48,83,51,81,54)
 path(ink,81,46,81,42,80,40);path(ink,82,48,87,48,91,46)
 path(ice,78,39,79,42,82,45,85,46)
 path(light,82,44,85,45,89,44)
 path(jade,83,51,88,49,91,46)
 path(sea,85,47,88,48,91,46);path(foam,81,53,79,55,76,60)
 // Tilted side profile. Light traces the brow, nose and jaw only.
 oval(ink,58,28,13,13)
 poly(ink,63,20,70,25,70,31,72,34,70,35,69,38,66,41,61,40,57,37)
 poly(plum,66,24,69,27,69,32,71,34,69,36,67,40,62,39,65,33)
 path(jade,68,24,70,27,70,31,72,34,70,35)
 path(sea,69,36,67,40,65,41,62,39)
 path(ink,65,31,68,32,70,31)
 fill(navy,44,36,40,13,66,10,70,26,60,21,60,35,44,36)
 fill(sea,43,30,44,15,60,11,69,22,56,16,53,30,43,30)
 stroke(foam,44,24,49,13,64,10,70,25)
 stroke(jade,35,39,52,35,57,18,65,21)
 stroke(deep,61,24,58,37,45,35,46,42)
 stroke(ink,66,23,62,30,69,37,58,42)
 stroke(blue,64,21,56,27,64,38,51,42)
 // Halo and iridescent pearl.
 oval(ice,87,39,6);oval(lilac,87,39,5);oval(peach,87,38,5)
 oval(light,87,38,4);oval(0xffffffff,86,37,3)
 star(91,35,4,white)
 for(let [x,y,r] of [[19,14,2],[10,16,1],[24,42,1],[108,46,3],[112,39,1],[105,52,1],[82,22,2],[72,13,1],[69,82,3],[65,87,1],[72,75,1],[29,106,2]]){
  ring(sea,x,y,r);dot(x,y-r,white);dot(x-1,y-r+1,foam)
 }
 for(let [x,y] of [[35,11],[77,34],[101,43],[113,18],[66,104],[107,77],[15,55]])star(x,y,2,ice)
},'voyage',{framed:false,pixelSize:1})
})
