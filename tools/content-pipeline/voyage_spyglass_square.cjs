// 1x1 voyage variant. Run with node tools/content-pipeline/voyage_spyglass_square.cjs
require('./stamp_pixel.cjs')(({rnd,rect,dot,line,oval,path,poly,star,card})=>{
card('spyglass_square',1,1,()=>{
 const [black,night,indigo,ink,mauve,rose,coral,orange,apricot,gold,cream,white,blue,sea,brown,brass]=
  ['000000','11162f','252249','393464','744575','b75770','e66a58','ff9054',
   'ffb458','ffda7b','fff0a6','fffade','24345c','41537a','743b31','e89340'].map(s=>parseInt(s+'ff',16))
 // Evening light over a distant headland
 for(let y=0;y<43;y++)for(let x=0;x<64;x++){
  const h=y-2-Math.abs(39-x)*.13
  dot(x,y,h<6?indigo:h<11?ink:h<16?mauve:h<21?rose:h<25?coral:h<30?orange:h<35?apricot:gold)
 }
 for(let i=0;i<16;i++)dot(rnd()*64,rnd()*9,i%3?mauve:apricot)
 poly(ink,0,5,8,5,13,8,20,9,23,11,0,11)
 poly(mauve,64,6,56,7,52,10,39,12,64,12)
 for(const [x,y,w,c] of [[2,12,13,coral],[16,10,12,rose],[27,14,11,coral],[35,13,11,rose],
 [46,12,13,coral],[57,13,7,orange],[5,20,10,apricot],[22,32,11,gold],[53,28,11,gold]])rect(c,x,y,w,1)
 path(night,20,15,23,16,24,18,26,16,28,16)
 path(night,30,12,32,13,34,11)
 oval(cream,44,36,13);oval(white,44,36,11)
 rect(gold,56,32,8,1);rect(cream,37,37,9,1);rect(gold,53,40,8,1)
 poly(rose,0,40,13,36,17,38,21,37,32,41,44,42,0,42)
 poly(mauve,64,34,60,36,57,39,54,40,53,42,64,42)
 poly(indigo,64,38,60,39,58,41,52,42,64,43)
 // Break up the light into narrow bands on the waves.
 for(const [y,c] of [[43,rose],[45,mauve],[48,sea],[51,blue],[57,night]])rect(c,0,y,64,64-y)
 for(let y=43;y<64;y++){
  const span=9-(y-43)*.29
  const x=44+(rnd()-.5)*6
  for(let j=0;j<3;j++)rect(y<49?rose:y<56?sea:blue,24+rnd()*40,y,rnd()*7,1)
  if(y%4!==1)rect(y<50?orange:rose,x-span,y,span*(1+rnd()),1)
  if(y%3!==0)rect(y<48?cream:y<54?gold:coral,x-span*.45,y,span*.9,1)
 }
 // Profile and cupped palm sit behind the telescope.
 poly(black,0,22,7,24,12,32,11,38,16,43,12,43,13,45,12,46,13,48,10,49,6,48,6,53,13,52,18,56,23,63,0,63)
 poly(black,0,21,5,18,10,22,11,25,21,21,14,30,0,35)
 // Sleeve, flared cuff, wrist and far thumb.
 poly(black,8,58,16,52,22,55,28,53,31,49,37,49,38,55,35,60,31,64,11,64)
 poly(black,29,48,38,46,39,49,30,52)
 poly(black,32,48,32,44,30,42,28,41,25,39,24,36,26,34,29,39,38,38,40,39,37,43,36,47)
 // Full-length brass tubes stepped out from a blue enamel barrel.
 const [rim,shadow,navy,teal,aqua,ice]=['100f22','472037','103052','107189','40d4ce','cefff2'].map(h=>parseInt(h+'ff',16))
 // Pivot the entire spyglass, including its highlights, at the eyepiece.
 const angle=20*Math.PI/180, c=Math.cos(angle), t=Math.sin(angle)
 const at=(u,v)=>[12+c*u+t*v,38-t*u+c*v]
 const local=(x,y)=>[c*(x-12)-t*(y-38),t*(x-12)+c*(y-38)]
 function barrel(start,end,r,colors){
  for(let y=5;y<47;y++)for(let x=5;x<62;x++){
   const [u,v]=local(x,y)
   const along=u+.38*Math.sqrt(Math.max(0,r*r-v*v))
   const d=Math.max(Math.abs(v),r+start-along,r+along-end)
   if(d>r)continue
   const shade=v/r
   dot(x,y,d>r-1?rim:colors[shade<-.65?0:shade<-.32?1:shade<0?2:shade<.32?3:shade<.58?4:5])
  }
 }
 const metal=[brass,white,gold,brass,brown,shadow]
 const enamel=[teal,aqua,teal,navy,navy,night]
 barrel(1,13,4,metal)
 barrel(0,3,4.6,enamel)
 barrel(3,6,4.6,metal)
 barrel(11,22,6,metal)
 barrel(11,14,6.4,metal)
 barrel(20,39,8.7,enamel)
 barrel(20,24,9,metal)
 barrel(36,44,10.5,metal)
 for(let u of [22,31])line(brass,...at(u,-6),...at(u,6))
 star(...at(27,0),4,gold);star(...at(27,0),2,white)
 // Raised lens rim with reflected sky.
 for(let y=8;y<39;y++)for(let x=37;x<63;x++){
  const [u,v]=local(x,y)
  const d=Math.hypot(1.52*(u-41),v)
  if(d>10.5)continue
  let c=rim
  if(d<9.4)c=v<-4?white:v<0?gold:v<6?brass:brown
  if(d<7.6)c=rim
  if(d<6.5)c=v<-3?teal:v<0?navy:night
  if(d<5.8&&d>4.3&&v>1)c=teal
  if(d<5.2&&d>4.1&&v>3)c=aqua
  dot(x,y,c)
 }
 star(...at(41,-3),3,ice);dot(...at(43,2),white)
 star(...at(20,-7),2,white)
 // Sunset glints on the glass and brass between the hooked fingertips.
 path(brown,26,38,32,37,37,35,41,34)
 path(brass,27,38,32,37,37,36,40,35)
 // Hand silhouette at the native pixel grid, from little finger to index.
 const grip=[
  '................',
  '........gb..gg..',
  '....gg..##b.##..',
  '....##.b##b.##..',
  '.#gb##.b##.g##b.',
  '###g###g##b###..',
  '.##b###b###b##..',
  '..##b##b#####...',
  '...##########...',
  '....#########...',
  '.....#######....',
  '......#####.....'
 ]
 grip.forEach((row,y)=>[...row].forEach((p,x)=>{
  if(p!=='.')dot(x+26,y+31,p==='#'?black:p==='g'?brass:brown)
 }))
},'voyage',{framed:false})
})

