// The captain at sundown. Independent companion to the tall stamp.
require('./stamp_pixel.cjs')(({rnd,rect,dot,line,oval,ring,path,poly,star,card})=>{
card('captain_square',1,1,()=>{
 const [ink,night,navy,blue,slate,mist,linen,cream,wine,red,scarlet,coral,bronze,ochre,gold,sun,umber,earth,skin,light]=
  ['080e20','101732','192949','29466a','547394','92b0bd','dfdaca','ffefbe',
   '541d36','9c2735','dc3e31','ff7250','85412c','c37a35','fbbd50','fff3a2',
   '52273b','914234','d87242','ffb362'].map(h=>parseInt(h+'ff',16))
 // Strips of cloud open around a low sun and distant cliffs.
 const sky=[navy,blue,0x514670ff,0x884065ff,0xbf5050ff,coral,0xff9144ff,0xffb850ff,0xffce68ff]
 for(let y=0;y<89;y++)for(let x=0;x<128;x++){
  const v=8.9-Math.hypot((x-92)*.53,y-77)*.114
  dot(x,y,sky[Math.max(0,Math.min(8,Math.floor(v+((x+y)%2)*.11)))])
 }
 for(let i=0;i<30;i++)dot(rnd()*126,2+rnd()*20,i%2?slate:mist)
 for(let [x,y,w,c] of [[0,17,32,blue],[10,19,44,blue],[84,11,16,blue],[96,13,34,blue],[103,21,26,0x884065ff],
 [84,23,30,0xbf5050ff],[0,49,46,coral],[0,53,21,light],[104,43,27,light],[109,47,19,gold]])rect(c,x,y,w,1)
 oval(sun,92,69,25);oval(cream,92,69,22)
 rect(gold,109,63,19,1);rect(sun,98,65,17,1);rect(light,92,78,31,1)
 poly(0xbb5750ff,127,72,122,75,120,78,111,82,108,86,89,88,127,89)
 poly(0x753451ff,127,81,119,82,114,86,101,88,127,88)
 for(let [y,c] of [[89,red],[92,0x783655ff],[97,blue],[104,navy],[116,night]])rect(c,0,y,128,128-y)
 for(let j=0;j<125;j++){
  let x=rnd()*128,y=89+rnd()*32
  rect(x<108&&x>80&&y<100?gold:y<96?coral:y<105?slate:blue,x,y,rnd()*10,1)
 }
 for(let [x,y] of [[110,38],[117,32],[100,43]]){
  path(night,x-5,y-2,x-2,y-2,x,y,x+2,y-3,x+5,y-4)
 }
 // Tied hair, loose strands and wind-blown scarf behind the raised collar.
 poly(ink,43,45,61,69,25,82,12,80,5,74,15,76,24,73,10,72,0,60,16,65,31,62)
 poly(slate,37,56,33,69,15,70,5,64,17,67,26,65)
 poly(mist,36,61,25,69,12,67,21,68,31,61)
 path(linen,8,60,18,63,30,59,37,60)
 path(blue,4,70,15,75,23,74);path(slate,4,74,10,78,18,79,24,77)
 poly(wine,42,77,18,81,0,77,0,89,17,94,35,88,14,97,0,96,0,102,23,100,51,84)
 poly(scarlet,40,79,14,83,0,79,8,86,24,87)
 line(coral,0,78,17,82)
 // Naval frock coat and turned lapels.
 poly(ink,0,127,1,111,8,100,33,88,23,68,53,75,82,81,96,101,114,110,126,127)
 poly(navy,9,127,13,101,35,93,33,79,60,94,68,127)
 poly(blue,27,72,51,79,68,109,41,96)
 poly(night,30,76,51,82,62,102,45,93)
 path(ochre,26,71,50,77,63,96);line(gold,27,71,47,76);line(slate,32,76,46,80)
 poly(wine,52,89,65,80,84,95,86,107,72,127)
 poly(scarlet,61,98,80,93,77,102,84,104,72,115)
 poly(mist,72,107,79,104,85,109,81,112,89,122,84,127,72,127)
 poly(cream,78,108,84,109,79,112,84,120,76,116)
 poly(navy,85,90,100,106,95,106,112,127,91,127,87,107)
 path(ochre,85,91,100,105,94,106,111,127)
 path(gold,89,97,95,105,90,104,99,121)
 poly(blue,44,93,66,103,75,127,66,127,45,110,55,107)
 path(gold,44,94,63,103,73,127)
 path(ochre,48,100,58,108,49,111,67,126)
 for(let [x,y] of [[46,117],[54,125],[103,111],[109,119]]){
  oval(ink,x,y,3);oval(ochre,x,y,2);line(sun,x-1,y-1,x+1,y-1)
 }
 // The illuminated shoulder is picked out in gold braid.
 poly(ink,2,114,8,101,29,92,44,98,42,115,33,121,12,117)
 for(let j=0;j<9;j++){
  let x=7+j*4,y=105-Math.floor(j/2)
  let h=11+j%3
  line(bronze,x,y,x-2,y+h,3);line(ochre,x,y,x-2,y+h)
  line(gold,x+1,y+1,x,y+6);dot(x-1,y+h+1,gold)
 }
 poly(ochre,5,104,13,98,30,93,43,97,39,102,21,101)
 poly(gold,7,103,16,98,30,94,39,97,25,96)
 path(sun,9,101,16,98,30,94,39,97)
 path(cream,8,105,23,101,39,102)
 star(30,98,3,sun)
 // Angular profile, mostly in shadow under the brim.
 poly(ink,33,43,80,36,84,45,82,53,86,60,91,65,90,68,85,70,88,77,83,88,72,98,54,91,36,72)
 poly(umber,45,49,77,42,81,47,80,55,89,66,82,68,83,77,66,82,49,69)
 poly(earth,58,59,74,53,80,54,89,66,81,68,79,71,65,68,56,73)
 poly(skin,79,52,84,61,90,66,83,66,80,64,74,67,72,66,76,61)
 poly(light,81,54,90,65,86,64,83,60)
 line(sun,84,58,90,65);line(cream,90,65,90,67)
 poly(ink,78,67,82,65,84,67,81,68)
 poly(skin,62,60,70,57,75,57,69,62,63,65)
 path(umber,60,57,66,59,72,58);line(umber,65,62,71,60)
 poly(ink,36,43,84,39,81,51,73,55,68,59,56,57,45,62)
 // A sliver of light in the eye beneath a swept silver eyebrow.
 poly(slate,57,50,65,48,73,50,80,49,76,54,69,52)
 poly(linen,63,49,72,49,80,50,75,52)
 poly(ink,65,52,70,53,77,52,80,54,76,57,71,57)
 poly(cream,68,55,77,53,78,55,74,56)
 rect(ink,74,53,3,3);dot(75,54,gold)
 line(earth,70,58,76,57);dot(78,55,light)
 // Hair, ear and sideburn.
 poly(ink,26,47,46,42,60,49,54,65,49,77,33,69,28,73,30,64,23,65,28,59,22,58)
 poly(blue,25,49,54,46,52,55,39,63,31,66,35,60,26,63,32,56,26,57)
 poly(slate,31,51,50,49,40,55,37,60,27,63,34,56)
 line(mist,29,55,38,51);path(mist,32,67,39,61,39,65,42,69)
 poly(ink,43,57,48,54,54,58,55,66,50,72,45,68)
 poly(earth,44,58,48,55,53,59,53,64,50,69,46,66)
 path(skin,45,61,45,58,48,56,52,58)
 path(umber,47,61,49,59,51,61,49,64,51,65)
 ring(gold,48,70,2,3);dot(47,72,sun)
 // Wind-combed white beard. Keep the jaw edge broken.
 poly(ink,54,53,60,58,61,66,74,70,83,71,86,77,86,84,81,92,74,98,74,95,66,100,67,96,58,92,53,85,50,86,46,76)
 poly(slate,55,53,58,61,63,68,78,73,85,77,84,85,77,93,78,89,70,97,69,94,59,90,53,81,52,84,49,76)
 poly(mist,56,61,64,70,82,76,79,87,74,91,75,85,69,92,56,80,58,84,53,78)
 poly(linen,59,66,69,72,63,71,73,81,82,77,84,81,79,88,80,83,74,88,71,83,71,87,63,80)
 poly(cream,78,80,85,76,85,82,81,88,82,83,76,88)
 path(blue,52,71,57,79,61,80);path(slate,60,74,66,81,68,86)
 path(mist,57,84,63,91,67,92);path(cream,83,86,77,93,78,90)
 poly(ink,62,74,72,68,82,69,86,73,84,76,77,75,70,77)
 line(earth,75,74,83,74);path(mist,69,77,76,75,82,76,85,75);line(cream,77,76,84,76)
 poly(mist,54,73,63,73,73,67,79,68,75,73,63,77,57,76)
 poly(linen,58,74,66,72,74,67,80,68,75,71,64,75)
 path(cream,66,72,75,67,80,68)
 poly(linen,81,68,86,69,89,74,85,73);line(cream,82,68,86,69)
 // Tricorne silhouette and sea-blue folded felt.
 poly(ink,6,31,22,35,36,32,47,19,58,14,72,14,79,18,86,29,94,29,109,22,105,34,96,43,83,48,52,49,29,54,16,48)
 poly(navy,9,34,29,38,43,31,53,20,66,17,76,19,85,33,94,32,106,26,100,37,88,43,54,44,29,50,19,47)
 poly(blue,19,41,31,40,46,32,56,21,72,18,61,24,52,36,38,42)
 poly(night,24,48,49,37,66,35,86,38,99,33,92,42,48,45)
 path(ochre,8,32,25,36,38,32,50,20,60,16,74,16,80,20,86,31,92,31,107,24)
 path(gold,9,33,25,37,38,33,50,21,60,17,74,17,79,20,85,32,93,32,107,25)
 path(cream,76,17,80,20,86,31);line(sun,94,31,106,25)
 path(ochre,12,39,20,47,29,51,55,46,80,45,96,41,103,34)
 path(gold,30,50,56,45,82,44,96,41,101,35)
 path(sun,67,45,83,44,95,41)
 // Gold anchor cockade and rope.
 oval(ink,67,32,10);ring(ochre,67,32,9)
 ring(gold,67,27,2);line(gold,67,29,67,39);line(ochre,68,31,68,37)
 line(sun,63,30,71,30);path(gold,61,33,63,36,67,38,71,36,73,33)
 poly(sun,60,35,61,32,63,34);poly(sun,71,34,73,32,74,35)
 dot(66,26,cream);dot(67,38,cream)
 // Red feather pinned at the port side.
 poly(ink,36,41,27,38,15,32,18,32,10,24,13,24,8,13,15,15,26,16,33,20,31,21,37,25,40,37)
 poly(wine,35,39,24,36,16,29,20,30,12,23,16,24,10,15,26,18,33,23,29,23,37,28)
 poly(scarlet,33,36,23,33,19,30,23,31,14,24,20,26,11,16,23,21,30,27)
 poly(red,35,36,30,25,18,18,28,20,35,26)
 path(coral,11,15,19,17,25,17,32,21);path(gold,16,19,27,26,38,41)
 oval(ink,37,41,5);oval(ochre,37,41,4);oval(gold,37,40,3);oval(red,37,40,2);dot(36,39,sun)
},'voyage',{framed:false,pixelSize:1})
})
