// Separate 1x1 voyage variant. Run with node tools/content-pipeline/voyage_anchor_square.cjs
require('./stamp_pixel.cjs')(({rnd,sin,dot,rect,line,path,poly,oval,ring,card})=>{
card('anchor_square',1,1,()=>{
 const [ink,abyss,trench,blue,sea,light,ray,weed,jade,steel,iron,frost,silver,bronze,gold,spark]=
  ['060f20','091731','0a2442','0e3856','10516c','176d81','238f99','116066','24958b','2f5772','17314c','d1ffeb','73b3bd','975542','edaa53','ffe59a'].map(s=>parseInt(s+'ff',16))
 // Turquoise light narrows and fades toward the bottom.
 const water=[abyss,trench,blue,sea,light,ray,0x40b8b4ff]
 for(let y=0;y<64;y++)for(let x=0;x<64;x++){
  const a=x+y*.41,b=x+y*.26
  let l=4.75-y*.088+sin(x*.16+y*.05)*.17
  if((a>21&&a<31)||(b>47&&b<51)||a<6)l+=1.45-y*.025
  if(a>12&&a<15||b>42&&b<44||a>36&&a<37)l+=.78
  dot(x,y,water[Math.max(0,Math.min(6,Math.floor(l+((x+y)%2)*.15)))])
 }
 for(let j=0;j<46;j++){
  const x=rnd()*64,y=rnd()*49
  dot(x,y,j%5?y<40?ray:sea:silver)
 }
 for(const [x,y,d] of [[9,15,1],[17,10,1],[54,17,-1]]){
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
 for(let x of [0,6,14,17,44,49,56,62])grass(x,54,6+rnd()*13,trench)

 // Taut chain, iron eye and beveled shank
 ring(ink,44,2,4,5);ring(steel,44,2,3,4);ring(iron,44,2,2,3)
 line(silver,41,1,42,0)
 poly(ink,34,15,42,18,30,52,21,49)
 poly(iron,35,16,40,18,29,50,23,48)
 poly(steel,35,17,38,18,26,48,23,48)
 line(silver,35,17,24,46)
 for(let r=7;r>=4;r--)ring([ink,steel,iron,ink][7-r],39,12,r)
 path(silver,33,12,34,9,36,7,39,6,42,7)
 path(frost,34,10,35,8,37,7)
 path(silver,36,15,39,16,42,15)
 line(ink,44,1,40,9,3);line(steel,45,1,41,9);line(silver,44,2,41,7)
 // Crossbar and bronze hardware
 poly(ink,19,14,54,26,52,31,17,19)
 line(iron,19,16,51,27,3);line(steel,19,15,51,26,2)
 line(silver,19,15,51,26)
 function boss(x,y,r){
  oval(ink,x,y,r);oval(bronze,x,y,r-1);oval(gold,x,y-1,r-2)
  dot(x-1,y-1,spark);dot(x,y,iron)
 }
 boss(18,17,3);boss(53,28,3);boss(35,22,4)
 for(let y of [29,32]){
  const x=y===29?29:28
  line(ink,x,y,x+6,y+2,2);line(bronze,x,y,x+6,y+2);line(gold,x,y,x+3,y+1)
 }
 // Swept arms and sharp asymmetric flukes
 poly(ink,9,31,16,31,18,39,24,44,29,46,38,44,45,39,51,43,44,50,30,55,20,52,12,43)
 poly(iron,10,32,15,32,17,40,23,45,29,47,39,45,45,40,49,43,43,49,30,53,21,51,13,42)
 poly(steel,11,32,14,32,17,41,23,45,29,47,39,45,46,40,44,45,36,49,26,50,16,44)
 path(silver,14,32,17,40,23,45);path(silver,30,46,38,44,45,40)
 poly(ink,9,23,22,34,13,33,7,39)
 poly(steel,10,26,19,33,13,31,9,36)
 poly(silver,10,26,13,31,9,36);line(frost,10,27,10,32)
 poly(ink,53,32,51,48,46,42,36,42)
 poly(steel,51,35,50,45,46,40,40,41)
 poly(silver,51,35,46,40,40,41);line(frost,51,35,43,39)
 // Gravel heaped over the crown, with dark kelp in front
 poly(abyss,0,40,10,44,17,48,27,51,35,49,44,47,54,42,63,42,63,63,0,63)
 poly(blue,0,41,10,44,17,48,28,51,38,49,51,44,63,42,63,48,45,49,24,55,13,51,0,49)
 path(steel,7,44,15,47,20,49,27,51,37,49,48,45,54,44)
 function rock(x,y,r){
  poly(ink,x-r,y,x-r+1,y-r+1,x+2,y-r,x+r,y-2,x+r,y+1,x,y+2)
  poly(iron,x-r,y,x-r+1,y-r+1,x+2,y-r,x+r,y-2,x+1,y-3)
  line(steel,x-r+1,y-r+1,x+1,y-r)
 }
 for(let p of [[4,49,7],[11,50,5],[17,52,4],[32,54,4],[43,52,5],[50,50,6],[60,49,8],[22,59,5],[54,59,6]])rock(...p)
 for(let j=0;j<54;j++)dot(rnd()*64,50+rnd()*11,j%4?iron:steel)
 for(let x of [0,4,10,50,56,60])grass(x,62,6+rnd()*13,x%4?weed:sea)
 grass(6,59,12,jade);grass(57,58,13,jade)
 for(let j=0;j<14;j++)oval(ink,j*5,63+sin(j)*2,6,3)
 for(let [x,y,r] of [[6,21,1],[23,29,2],[20,24,1],[54,9,2],[58,13,1],[42,34,1]]){
  ring(light,x,y,r);dot(x,y-r,frost);dot(x-1,y-r+1,silver)
 }
},'voyage',{framed:false})
})

