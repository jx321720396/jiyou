require('./stamp_pixel.cjs')(({K,N,B,T,V,M,I,G,Y,O,R,D,F,S,L,A,P,U,Z,X,tau,rnd,round,cos,sin,dot,rect,line,path,poly,oval,ring,star,box,sea,card,sheet,brass,dims})=>{
const ids='fool magician high_priestess empress emperor hierophant lovers chariot strength hermit wheel_of_fortune justice hanged_man death temperance devil tower star moon sun judgement world'.split(' ')
const numerals='0 I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI'.split(' ')
function numeral(s){
 let x=32-Math.floor((s.length*7-2)/2)
 for(let a of s){
 if(a==='I'){rect(I,x,10,5,1);rect(I,x,16,5,1);line(I,x+2,10,x+2,16)}
 if(a==='X'){line(I,x,10,x+4,16);line(I,x+4,10,x,16)}
 if(a==='V')path(I,x,10,x+2,16,x+4,10)
 if(a==='0')ring(I,x+2,13,2,3)
 x+=7
 }
}
function nightSky(){
 for(let j=0;j<5;j++)rect([U,A,P,D,U][j],7,30+j*16,50,16)
 for(let j=0;j<55;j++){let x=9+rnd()*45,y=24+rnd()*72;if(j%10)dot(x,y,X);else star(x,y,2)}
}
function arcana(i,draw,background=nightSky){
 card(String(i).padStart(2,'0')+'_'+ids[i],1,2,()=>{
 rect(Z,0,0,64,128)
 background()
 for(let d of [-1,1]){
 let x=32+24*d
 path(G,x,104,x,42,32+21*d,32,32+12*d,24,32,20)
 path(Y,x-d*2,102,x-d*2,43,32+19*d,33,32,20)
 for(let y of [30,88,103])star(x,y,3,Y)
 for(let j=0;j<9;j++)dot(x,50+j*4,Y)
 poly(Z,6,105,32,93,57,104,57,121,6,121)
 }
 draw()
 rect(Z,10,8,44,11);numeral(numerals[i])
 for(let d of [-1,1]){
 path(G,32,118,32+d*20,107,32+d*22,102)
 path(Y,32,119,32+d*16,115,32+d*24,106)
 star(32+21*d,13,3);star(32+11*d,111,2,G)
 }
 star(32,113,6,Y);star(32,113,3,I)
 },'tarot')
}
function halo(x,y,r){
 for(let j=0;j<24;j++){let a=tau*j/24,b=r+(j%2?2:5);line(G,x+r*cos(a),y+r*sin(a),x+b*cos(a),y+b*sin(a))}
 oval(U,x,y,r);ring(Y,x,y,r);ring(G,x,y,r-2)
}
function head(x,y,hair,beard=false){
 oval(K,x,y,9,11);oval(hair,x,y,8,10);oval(F,x,y+1,6,8);oval(I,x+1,y,5,7)
 poly(hair,x-7,y+2,x-6,y-7,x+4,y-8,x+7,y-2,x+2,y-5,x-2,y-2)
 for(let d of [-1,1])line(K,x+d*2,y+1,x+d*4,y)
 if(beard)poly(hair,x-6,y+3,x,y+6,x+6,y+3,x+3,y+10,x,y+13,x-5,y+9)
 else line(R,x,y+5,x+2,y+5)
}
function robe(x,y,c,b,hair,beard=false){
 poly(K,x-12,y+11,x,y+5,x+12,y+11,x+17,101,x-18,101)
 poly(c,x-11,y+12,x,y+6,x+11,y+12,x+15,99,x-16,99)
 poly(b,x-8,y+13,x,y+19,x+8,y+13,x+6,y+27,x+10,97,x-9,97,x-5,y+28)
 path(Y,x-10,y+12,x,y+21,x+10,y+12)
 for(let d of [-1,1])path(G,x+d*9,y+17,x+d*7,y+29,x+d*13,98)
 star(x,y+21,3);head(x,y,hair,beard)
}
function crown(x,y){
 poly(G,x-8,y,x-9,y-10,x-4,y-5,x,y-13,x+4,y-5,x+9,y-10,x+8,y)
 line(Y,x-7,y-1,x+7,y-1,2);star(x,y-4,3,I);dot(x,y-4,R)
}
function wings(x,y,c=I){
 for(let d of [-1,1])for(let j=0;j<6;j++){
 let a=x+d*21
 poly(j%2?X:c,x,y+15,a,y-16+j*5,a-d*2,y-6+j*5,x+d*9,y+24)
 }
}
function cup(x,y){
 poly(Y,x-5,y,x+5,y,x+3,y+6,x,y+8,x-4,y+5)
 rect(G,x-1,y+6,3,6);rect(Y,x-4,y+11,9,2);line(I,x-4,y+1,x+3,y+1)
}
function lunar(x,y,r){oval(I,x,y,r);oval(U,x+4,y-3,r-1)}
function staff(x,y){line(G,x,y,x,101,2);line(Y,x,y,x,101);star(x,y,5)}
// 0 · 愚者 — 寄往未知。航空信纸飞离崖边，只有白花留在原地。
const [plum,mauve,rose,coral,peach,ivory,fold,scarlet]=
 [0x462960ff,0x784282ff,0xb45582ff,0xee7878ff,0xffac7fff,0xfff8d9ff,0xd8a392ff,0xe33d46ff]

function dawn(){
 poly(U,8,43,13,33,32,21,51,33,56,43,56,103,8,103)
 poly(plum,9,56,25,50,46,51,55,47,55,102,9,102)
 poly(A,9,71,24,67,41,69,55,65,55,101,9,101)
 poly(mauve,9,78,24,73,40,75,55,71,55,101,9,101)
 rect(rose,9,78,47,20)
 for(let [x,y] of [[16,40],[29,31],[31,25],[49,45],[51,53],[14,63],[35,71],[45,63],[19,47],[27,42],[23,36],[30,39],[50,66]])dot(x,y,X)
 star(21,37,3,Y);dot(21,37,ivory);star(49,60,2);dot(28,29,Y)
 // The first light breaks through a narrow bank of cloud.
 for(let [x,y,a,b] of [[30,33,32,34],[33,29,34,31],[38,28,38,30],[42,30,41,31],[45,33,44,34]])line(Y,x,y,a,b)
 oval(G,38,36,5,4);oval(Y,38,36,4,4)
 rect(U,31,38,14,3);rect(rose,27,38,19,1);rect(peach,34,37,10,1)
 rect(coral,30,37,5,1);rect(mauve,34,39,7,1);line(I,37,33,39,33)
 path(rose,13,46,17,46,19,44,21,44,23,46,25,46)
 rect(mauve,14,47,8,1);rect(coral,18,45,3,1)
}

arcana(0,()=>{
 // Layers of cloud below the cliff, with the warmest edge on the horizon.
 for(let [c,x,y,w] of [[rose,42,70,12],[coral,46,69,5],[rose,32,73,8],[coral,35,72,3],
   [rose,38,76,16],[coral,44,75,10],[peach,49,74,5],[coral,28,79,12],
   [coral,11,81,43],[peach,24,82,30],[Y,37,82,12],[coral,11,83,43],[peach,31,84,10]])rect(c,x,y,w,1)
 function clouds(light,mid,shade,...edge){
  for(let [dy,c] of [[0,light],[1,mid],[3,shade]]){
   const p=edge.map((v,i)=>i%2?v+dy:v)
   poly(c,...p,53,103,11,103)
  }
 }
 clouds(peach,coral,rose,11,86,22,84,27,84,30,86,37,86,40,87,43,87,48,84,51,84,53,82)
 clouds(coral,rose,mauve,11,86,20,89,29,92,32,89,35,89,37,91,40,91,44,88,47,88,50,86,53,86)
 clouds(rose,mauve,A,11,95,19,98,24,94,27,94,30,96,33,96,36,99,39,99,43,95,47,95,50,92,53,92)
 line(rose,28,87,34,87);line(coral,46,85,49,85);line(peach,32,89,34,89)
 poly(U,11,101,26,99,33,104,40,104,48,100,53,100,53,104,41,110,25,110,11,104)
 // One continuous gust curls up from the ledge.
 path(Y,12,83,12,81,14,79,20,76,22,74,22,72,21,71,19,71,18,72,18,73,19,74)
 path(Y,17,78,15,78,12,75,12,73,14,71,20,68,23,65)
 path(G,13,69,18,66,20,64)
 // Airmail folds. Leave a wedge of sky between the two trailing points.
 poly(Z,11,55,52,40,39,70,30,65,23,70,22,60)
 poly(ivory,13,55,51,41,23,59)
 poly(fold,23,59,51,41,24,68)
 poly(rose,24,68,27,61,32,63)
 poly(I,27,61,51,41,38,68)
 line(ivory,27,61,50,42)
 for(let [x,y] of [[34,65],[37,59],[40,53],[44,47]]){
  poly(scarlet,x,y,x+2,y-2,x+5,y-2,x+4,y)
 }
 // Windblown rose and a receding, broken rock face.
 poly(Z,11,93,26,90,24,96,22,97,21,102,18,105,17,108,11,104)
 poly(A,11,94,24,92,21,96,20,100,18,102,19,96,13,103)
 poly(U,11,99,16,95,12,103)
 path(P,17,95,15,98,15,99);line(P,22,93,20,96)
 poly(T,11,91,17,89,25,90,16,93,11,96)
 path(V,11,91,17,89,25,90);line(M,18,89,23,89)
 path(T,15,90,17,87,19,83,21,82)
 poly(V,17,88,14,87,13,84,16,85)
 poly(V,18,87,21,85,24,86,21,87)
 line(M,20,86,22,86);dot(15,85,M)
 oval(plum,20,82,4,3);rect(plum,17,80,8,3)
 for(let [x,y] of [[21,80],[23,81],[22,83],[19,83],[18,81]])oval(ivory,x,y,1)
 rect(I,19,81,3,2);rect(Y,20,81,2,2);dot(20,82,G)
},dawn)
arcana(1,()=>{
 robe(32,49,R,I,D)
 for(let d of [-1,1])ring(Y,32+5*d,30,5,3)
 line(R,21,62,13,44,5);line(I,14,48,14,29,2);star(14,29,4)
 line(R,41,62,49,80,4);rect(I,50,82,2,7)
 rect(O,10,89,44,7);rect(Y,10,89,44,1);cup(19,76);brass(41,83,5);line(X,23,87,35,80,2)
})
arcana(2,()=>{
 for(let x of [11,47]){rect(x===11?K:X,x,37,7,62);rect(Y,x-1,36,9,4)}
 halo(32,48,15);robe(32,49,B,T,N);lunar(31,36,7)
 rect(I,22,75,21,13);for(let j=0;j<3;j++)rect(O,25,78+j*3,15,1)
 lunar(37,97,8)
})
arcana(3,()=>{
 halo(32,47,15);robe(32,48,R,I,G);crown(32,42);staff(15,50)
 for(let j=0;j<10;j++){let x=12+4*j,y=94+sin(j)*5;line(V,x,y,x,103);oval(R,x,y,3);dot(x,y,Y)}
 ring(Y,44,74,6);line(Y,44,80,44,90);line(Y,40,85,48,85)
})
arcana(4,()=>{
 rect(D,11,42,42,57);box(G,12,43,40,56)
 for(let x of [14,50]){brass(x,44,6);ring(D,x,45,3)}
 robe(32,47,D,R,X,true);crown(32,41);staff(15,55);ring(Y,15,51,4)
 brass(45,75,6);star(45,68,3)
})
arcana(5,()=>{
 robe(32,48,R,D,X,true);crown(32,42);rect(Y,25,36,15,2);staff(48,35)
 for(let j=0;j<3;j++)rect(Y,45-j,39+j*5,7+2*j,2)
 line(I,16,67,16,56,3);line(I,20,60,20,55)
 for(let d of [-1,1]){ring(Y,32+d*8,84,4);line(Y,32+d*5,87,32-d*9,101,2);line(Y,32-d*9,99,32-d*12,96,2)}
})
arcana(6,()=>{
 halo(32,42,12);wings(32,48);head(32,43,G)
 poly(R,21,56,26,52,32,57,38,52,43,56,32,69)
 for(let d of [-1,1]){let x=32+d*13;oval(d<0?B:R,x,96,10,14);head(x,78,d<0?D:G);line(I,x,88,32,95,2)}
})
arcana(7,()=>{
 halo(32,45,14);robe(32,45,N,B,D);crown(32,39)
 rect(T,12,68,40,23);box(Y,12,68,40,23);star(32,78,9)
 for(let x of [16,48]){brass(x,92,10);oval(N,x,92,7);for(let j=0;j<8;j++)line(Y,x,92,x+7*cos(j*tau/8),92+7*sin(j*tau/8))}

})
arcana(8,()=>{
 robe(26,48,I,X,O);for(let x of [22,30])ring(Y,x,30,4,3)
 oval(O,37,81,18,20);for(let j=0;j<12;j++)oval(j%2?G:O,37+14*cos(j*tau/12),81+15*sin(j*tau/12),5)
 oval(Y,37,80,12,13);for(let x of [31,43])oval(K,x,78,2)
 oval(I,37,86,7,4);poly(D,34,83,40,83,37,86);line(I,17,61,34,65,3)
})
arcana(9,()=>{
 poly(N,11,99,17,52,25,34,32,32,42,52,48,102)
 poly(B,12,99,20,49,27,36,33,40,22,66,29,97)
 oval(K,30,51,9,12);head(31,51,X,true);staff(15,57)
 line(X,31,65,48,59,3);halo(47,72,9);box(G,41,63,12,18);star(47,72,6)
})
arcana(10,()=>{
 halo(32,64,21);oval(N,32,64,18)
 for(let j=0;j<8;j++){let t=j*tau/8,x=32+18*cos(t),y=64+18*sin(t);line(G,32,64,x,y,2);oval(Y,x,y,2)}
 ring(Y,32,64,13);brass(32,64,7);star(32,64,5)
 crown(32,39);for(let x of [16,48]){lunar(x,94,6);star(x,36,4)}
})
arcana(11,()=>{
 robe(32,48,R,D,G);crown(32,42);rect(K,25,47,15,3)
 line(Y,14,68,50,68,2);star(32,68,4)
 for(let x of [17,47]){path(I,x-6,82,x,68,x+6,82);poly(G,x-7,82,x+7,82,x+4,86,x-4,86);rect(Y,x-7,82,15,1)}
 poly(I,32,72,34,92,32,99,30,92);line(Y,27,91,37,91)
})
arcana(12,()=>{
 rect(O,11,33,43,4);rect(G,11,33,43,1)
 for(let x of [14,50]){line(O,x,32,x,98,3);for(let j=0;j<8;j++)oval(V,x+sin(j)*3,36+j*8,2,4)}
 halo(32,87,14);line(R,29,38,29,68,5);line(R,29,60,43,52,4);line(R,43,52,24,48,4);ring(Y,31,39,4)
 poly(B,23,62,39,62,44,77,21,77);poly(Y,23,61,40,61,32,66)
 oval(G,32,89,9);oval(I,32,85,7);line(K,28,87,30,87);line(K,34,87,36,87)
})
function skull(x,y){
 oval(I,x,y,10,10);rect(X,x-6,y+5,13,9)
 for(let d of [-1,1])oval(K,x+d*5,y,3,4)
 poly(K,x,y+3,x-2,y+6,x+2,y+6)
 for(let j=-4;j<=4;j+=2)line(K,x+j,y+10,x+j,y+13)
}
arcana(13,()=>{
 halo(30,54,17);poly(K,9,101,17,57,21,40,32,36,43,44,54,101)
 skull(30,53)
 line(O,15,104,47,35,3);poly(X,48,38,37,31,22,33,9,45,22,28,36,25,51,32)
 line(I,48,33,34,27);for(let j=0;j<4;j++)line(I,22,79+j*2,29,82+j*2)
 star(40,91,7,R);star(40,91,4,I)
})
arcana(14,()=>{
 halo(32,43,13);wings(32,58);robe(32,44,I,X,G)
 poly(R,27,66,32,58,37,66)
 cup(17,63);cup(46,81);for(let j=0;j<3;j++)line(j===1?M:V,22,65+j,44,81+j)
})
arcana(15,()=>{
 wings(32,60,K);robe(32,54,D,K,R,true)
 for(let d of [-1,1]){poly(G,32+d*6,50,32+d*16,43,32+d*19,31,32+d*13,39,32+d*4,42);line(Y,32+d*2,55,32+d*5,54)}
 path(Y,32,43,25,28,42,34,22,34,39,28,32,43)
 for(let j=0;j<11;j++)ring(X,12+4*j,81+12*sin(j*Math.PI/10),3,4)
 for(let x of [14,50])poly(R,x-6,101,x,84,x+2,94,x+5,89,x+5,101)
})
arcana(16,()=>{
 poly(K,12,103,42,103,48,52,22,48);poly(L,16,101,37,101,44,52,23,49)
 for(let j=0;j<8;j++)line(D,23-j,52+j*6,44-j,55+j*6)
 for(let j=0;j<3;j++)rect(K,29-j*2,59+j*13,6,9)
 crown(25,43);poly(Y,48,24,25,55,35,52,21,82,47,44,36,46,54,23)
 path(I,49,26,30,51,40,49,25,75)
 for(let j=0;j<22;j++)oval(j%2?R:Y,j%3?13+rnd()*7:45+rnd()*7,51+rnd()*48,1,2)
})
function sky(r){
 poly(A,6,90,18,69,25,78,44,62,57,89)
 poly(U,6,92,26,74,38,84,48,74,58,94)
 rect(B,7,91,50,12)
 for(let j=0;j<34;j++)rect(j%3?V:r,10+rnd()*40,92+rnd()*10,5,1)
}
arcana(17,()=>{
 sky(I);halo(32,53,17)
 for(let j=0;j<8;j++){let a=tau*j/8,r=j%2?14:22
 poly(j%2?G:Y,32+r*cos(a),53+r*sin(a),32-4*sin(a),53+4*cos(a),32+4*sin(a),53-4*cos(a))}
 star(32,53,12);for(let j=0;j<7;j++)star(12+40*(j%2),33+j*8,3)
 cup(18,81);line(M,22,82,33,97,2)
})
arcana(18,()=>{
 sky(I);halo(32,49,16);lunar(32,49,14);star(37,46,5)
 for(let x of [10,44]){rect(N,x,67,10,25);rect(X,x,65,10,4);rect(Y,x+4,74,2,6)}
 path(I,32,72,28,81,36,87,31,94)
 oval(R,32,98,3,6);for(let d of [-1,1]){line(R,32,98,32+d*6,93,2);oval(F,32+d*6,93,2)}
})
arcana(19,()=>{
 sky(Y);halo(32,51,18);oval(G,32,51,15);oval(Y,32,50,14)
 for(let x of [26,38])path(D,x-2,50,x,48,x+2,50)
 path(O,27,55,31,58,34,58,37,55)
 for(let x of [15,26,38,49]){let y=86+sin(x)*5;line(V,x,y,x,103,2);star(x,y,7,Y);oval(G,x,y,4);oval(D,x,y,2)}
})
arcana(20,()=>{
 halo(32,44,14);wings(32,51);head(32,44,G)
 poly(I,23,54,39,54,47,73,18,73)
 poly(Y,34,49,39,50,22,73,22,83,10,71,20,70)
 rect(R,27,59,12,15);rect(I,32,60,2,12);rect(I,28,64,10,2)
 for(let x of [17,32,47]){oval(X,x,90,4);rect(X,x-3,95,7,8);for(let d of [-1,1])line(I,x,99,x+d*6,88,2)}
})
arcana(21,()=>{
 ring(G,32,64,21,38)
 for(let j=0;j<40;j++){let t=j*tau/40;oval(j%2?V:T,32+20*cos(t),64+37*sin(t),3,4);dot(32+20*cos(t),64+37*sin(t),Y)}
 halo(32,63,16);oval(B,32,63,14);ring(M,32,63,8,14);ring(M,32,63,14,6)
 poly(V,19,58,25,52,33,55,29,60,34,64,27,64,23,60);poly(M,33,66,42,62,39,71,33,76)
 for(let y of [30,98]){poly(R,22,y-4,42,y+4,42,y-4,22,y+4);star(32,y,4)}
 for(let x of [14,50])for(let y of [36,91])star(x,y,4)
})
sheet('tarot',6,140,268)


})
