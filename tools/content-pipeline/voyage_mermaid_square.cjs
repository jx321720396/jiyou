// Mermaid in the deep. Refine the profile, pearl and hands on the final pixel grid.
const deepSea=require('./voyage_deep_sea.cjs')
require('./stamp_pixel.cjs')(({dot,path,line,poly,oval,card})=>{
card('mermaid_square',1,1,()=>{
 deepSea('mermaid_square',dot,128)
 const black=0x000000ff,ink=0x010510ff,jade=0x008f8bff,sea=0x065e6bff
 const glow=0x24e8ceff,mint=0x77ffe6ff,ice=0xaffff0ff,pearl=0xecfff9ff
 // The nose and chin read entirely in silhouette.
 poly(black,68,23,71,24,72,26,72,28,71,31,70,32,71,34,70,35,70,36,69,36,67,39,65,39,62,36,63,30,65,26)
 // Separate the two palms with a sliver of reflected light.
 poly(ink,73,49,75,43,78,40,79,40,77,44,81,42,84,42,87,39,87,42,84,46,78,48,75,50)
 path(jade,71,50,74,46,75,43,78,40)
 path(mint,76,42,78,40,79,40)
 path(glow,74,49,77,45,79,44,81,43,83,43)
 path(ice,81,43,83,43,86,40,87,39)
 path(sea,82,45,85,44,87,41)
 line(ink,80,42,83,42)
 oval(mint,82,38,3);oval(ice,82,37,2)
 line(pearl,81,36,83,36);line(pearl,80,37,82,37)
 dot(81,38,pearl);dot(83,40,glow)
 for(const [x,y] of [[40,73],[43,72],[38,81],[51,91],[59,104],[63,104],[82,105],[109,60]])dot(x,y,glow)
},'voyage',{framed:false,pixelSize:1})
})
