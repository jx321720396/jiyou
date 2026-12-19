const deepSea=require('./voyage_deep_sea.cjs')

module.exports=function leviathan({card,dot,line}){
 // Leviathan (利维坦) keeps the original whale asset ID.
 card('whale',2,1,()=>{
  deepSea('leviathan',dot)
  // Redraw the tiny shoal and single-pixel glints on the final grid.
  const dark=0x010712ff
  for(const [x,y,len] of [[26,19,6],[30,24,9],[44,26,6],[50,30,7],[60,11,6],[69,16,9],[84,16,6],[91,18,4],[97,21,5],[110,14,5]]){
   line(dark,x+1,y,x+len-1,y)
   dot(x,y-1,dark);dot(x,y+1,dark)
   if(len>5)line(dark,x+3,y-1,x+len-3,y-1)
   if(len>6)line(dark,x+3,y+1,x+len-3,y+1)
  }
  for(const [x,y] of [[28,96],[32,93],[54,69],[63,69],[66,65],[69,66],[83,82],[89,80],[127,56],[132,52],[173,49],[193,43],[104,103]]){
   dot(x,y,x%3?0x04aba6ff:0x27f5d6ff)
  }
 },'voyage',{framed:false,pixelSize:1})
}
