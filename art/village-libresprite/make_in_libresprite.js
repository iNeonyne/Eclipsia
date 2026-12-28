// Hand-authored pixel construction executed INSIDE LibreSprite 1.3 (JS API).
// No AI generation, no cutout: every pixel placed by these drawing routines.
var W=512,H=640;
function RNG(seed){var s=seed;return function(){s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff;};}
var rnd=RNG(12345);
function C(hex){return [parseInt(hex.substr(1,2),16),parseInt(hex.substr(3,2),16),parseInt(hex.substr(5,2),16),255];}
var buf=null;
function px(x,y,c){x=Math.round(x);y=Math.round(y);if(x<0||y<0||x>=W||y>=H)return;var i=(y*W+x)*4;buf[i]=c[0];buf[i+1]=c[1];buf[i+2]=c[2];buf[i+3]=c[3];}
function rect(x,y,w,h,c){for(var j=0;j<h;j++)for(var i=0;i<w;i++)px(x+i,y+j,c);}
function ellipse(cx,cy,rx,ry,c){for(var y=-ry;y<=ry;y++)for(var x=-rx;x<=rx;x++)if((x*x)/(rx*rx)+(y*y)/(ry*ry)<=1)px(cx+x,cy+y,c);}
function inPoly(x,y,p){var inside=false;for(var i=0,j=p.length-1;i<p.length;j=i++){var xi=p[i][0],yi=p[i][1],xj=p[j][0],yj=p[j][1];if(((yi>y)!==(yj>y))&&(x<(xj-xi)*(y-yi)/(yj-yi)+xi))inside=!inside;}return inside;}
function poly(p,c){var minx=1e9,maxx=-1e9,miny=1e9,maxy=-1e9,i;for(i=0;i<p.length;i++){minx=Math.min(minx,p[i][0]);maxx=Math.max(maxx,p[i][0]);miny=Math.min(miny,p[i][1]);maxy=Math.max(maxy,p[i][1]);}for(var y=miny;y<=maxy;y++)for(var x=minx;x<=maxx;x++)if(inPoly(x,y,p))px(x,y,c);}
function line(x1,y1,x2,y2,w,c){var d=Math.max(Math.abs(x2-x1),Math.abs(y2-y1),1);for(var i=0;i<=d;i++){var t=i/d;ellipse(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,w/2,c);}}
function outline(p,w,c){for(var i=0;i<p.length;i++){var a=p[i],b=p[(i+1)%p.length];line(a[0],a[1],b[0],b[1],w,c);}}
function dab(x,y,s,c){rect(x,y,s,Math.max(2,s-1),c);px(x-1,y+1,c);px(x+s,y+1,c);}
function texture(p,cols,n,smin,smax){var minx=1e9,maxx=-1e9,miny=1e9,maxy=-1e9,i;for(i=0;i<p.length;i++){minx=Math.min(minx,p[i][0]);maxx=Math.max(maxx,p[i][0]);miny=Math.min(miny,p[i][1]);maxy=Math.max(maxy,p[i][1]);}for(i=0;i<n;i++){var x=minx+rnd()*(maxx-minx),y=miny+rnd()*(maxy-miny);if(inPoly(x,y,p))dab(x,y,smin+rnd()*(smax-smin),C(cols[Math.floor(rnd()*cols.length)]));}}
function leafCluster(x,y,r,cols){for(var i=0;i<26;i++){var a=rnd()*6.283,d=rnd()*r;dab(x+Math.cos(a)*d,y+Math.sin(a)*d*0.7,4+rnd()*5,C(cols[Math.floor(rnd()*cols.length)]));}}
var OUT=C("#241610");

// ---------- COTTAGE B ----------
function cottage(){
 buf=new Uint8Array(W*H*4); rnd=RNG(777);
 var apex=[256,150],eL=[84,344],eF=[256,430],eR=[428,344];
 var wallL=[[128,358],[256,422],[256,586],[128,522]];
 var wallR=[[256,422],[384,358],[384,522],[256,586]];
 // smoke
 var smoke=[[352,196,26],[382,168,32],[420,140,38],[452,116,30]];
 for(var i=0;i<smoke.length;i++){ellipse(smoke[i][0],smoke[i][1],smoke[i][2],smoke[i][2]*0.72,C("#dfe7ea"));ellipse(smoke[i][0]-8,smoke[i][1]-8,smoke[i][2]*0.6,smoke[i][2]*0.42,C("#ffffff"));}
 // walls
 poly(wallL,C("#f0dcb4")); poly(wallR,C("#b7a583"));
 texture(wallL,["#f7e8c4","#e6cfa2","#fff3d0"],260,3,6);
 texture(wallR,["#a89372","#c4ae87","#8fa093"],260,3,6);
 // stone base bands
 var baseL=[[128,486],[256,550],[256,586],[128,522]],baseR=[[256,550],[384,486],[384,522],[256,586]];
 poly(baseL,C("#9a958c"));poly(baseR,C("#6f7a78"));
 texture(baseL,["#b5afa4","#847e74","#c9c2b2"],160,5,10);
 texture(baseR,["#7d8a86","#5d6a68","#93a29c"],160,5,10);
 // wall-plane helpers
 function wp(side,u,v){if(side<0)return [128+128*u,358+64*u+164*v];return [256+128*u,422-64*u+164*v];}
 function wpoly(side,u1,v1,u2,v2,c){poly([wp(side,u1,v1),wp(side,u2,v1),wp(side,u2,v2),wp(side,u1,v2)],c);}
 // timber beams
 wpoly(-1,0,0,1,0.055,C("#6b3f22"));wpoly(1,0,0,1,0.055,C("#4e2e1a"));
 wpoly(-1,0,0,0.06,1,C("#6b3f22"));wpoly(1,0.94,0,1,1,C("#4e2e1a"));
 line(256,422,256,586,11,C("#5a351e"));
 var a=wp(-1,0.06,0.42),b=wp(-1,0.34,0.06);line(a[0],a[1],b[0],b[1],8,C("#6b3f22"));
 a=wp(1,0.66,0.06);b=wp(1,0.94,0.42);line(a[0],a[1],b[0],b[1],8,C("#4e2e1a"));
 // door (left wall, arched)
 var door=[wp(-1,0.40,0.42),wp(-1,0.52,0.30),wp(-1,0.66,0.42),wp(-1,0.66,1.0),wp(-1,0.40,1.0)];
 poly(door,C("#7a4a26"));outline(door,6,OUT);
 for(var u=0.46;u<0.66;u+=0.065){var p1=wp(-1,u,0.38),p2=wp(-1,u,0.99);line(p1[0],p1[1],p2[0],p2[1],3,C("#5a351e"));}
 var hp=wp(-1,0.62,0.68);ellipse(hp[0],hp[1],6,6,C("#2b2b30"));ellipse(hp[0]-2,hp[1]-2,2,2,C("#d9b45c"));
 // windows
 function window_(side,u1,v1,u2,v2,glow){
   wpoly(side,u1-0.03,v1-0.04,u2+0.03,v2+0.04,C("#5a351e"));
   wpoly(side,u1,v1,u2,v2,C(glow));
   var m1=wp(side,(u1+u2)/2,v1),m2=wp(side,(u1+u2)/2,v2);line(m1[0],m1[1],m2[0],m2[1],5,C("#5a351e"));
   m1=wp(side,u1,(v1+v2)/2);m2=wp(side,u2,(v1+v2)/2);line(m1[0],m1[1],m2[0],m2[1],5,C("#5a351e"));
   var s1=wp(side,u1+0.03,v1+0.04),s2=wp(side,u1+0.10,v2-0.05);line(s1[0],s1[1],s2[0],s2[1],4,C("#fff6d8"));
   // flower box
   wpoly(side,u1-0.02,v2+0.05,u2+0.02,v2+0.13,C("#6b3f22"));
   for(var i=0;i<16;i++){var fp=wp(side,u1+rnd()*(u2-u1),v2+0.03+rnd()*0.05);leafCluster(fp[0],fp[1],9,["#3f7d2e","#5da244","#2c5c26"]);if(rnd()<0.7)ellipse(fp[0],fp[1]-4,4,4,C(["#e2543e","#f2a0b5","#ffd166"][Math.floor(rnd()*3)]));}
 }
 window_(-1,0.08,0.40,0.30,0.68,"#ffb84d");
 window_(1,0.12,0.40,0.34,0.68,"#e89a3c");
 window_(1,0.56,0.42,0.76,0.66,"#7fb3b0");
 // ivy left wall + roses
 for(i=0;i<22;i++){var ip=wp(-1,0.02+rnd()*0.16,0.15+rnd()*0.8);leafCluster(ip[0],ip[1],15,["#2c5c26","#3f7d2e","#6fbf4a","#1e4630"]);if(rnd()<0.4)ellipse(ip[0]+6,ip[1]-6,4,4,C("#d94f6a"));}
 // firewood right wall
 for(i=0;i<12;i++){var fx=318+(i%4)*22,fy=548-Math.floor(i/4)*20;ellipse(fx,fy,11,11,C("#8a5a30"));ellipse(fx,fy,7,7,C("#c99a5e"));ellipse(fx,fy,3,3,C("#8a5a30"));}
 // lantern by door
 var lp=wp(-1,0.74,0.40);line(lp[0],lp[1]-26,lp[0],lp[1],4,OUT);rect(lp[0]-9,lp[1],18,24,C("#2b2b30"));rect(lp[0]-6,lp[1]+4,12,15,C("#ffca6a"));
 // roof faces
 var roofL=[eL,eF,apex],roofR=[eF,eR,apex];
 poly(roofL,C("#c98f3d"));poly(roofR,C("#8a5f2e"));
 // thatch strokes along slope
 for(i=0;i<520;i++){
   var t=rnd(),s=rnd();
   var x1=eL[0]+(eF[0]-eL[0])*t,y1=eL[1]+(eF[1]-eL[1])*t;
   var x=x1+(apex[0]-x1)*s,y=y1+(apex[1]-y1)*s;
   line(x,y,x-7,y+13,3,C(["#e0aa52","#b57e34","#f0c06a","#9c6c2c"][Math.floor(rnd()*4)]));
 }
 for(i=0;i<520;i++){
   var t2=rnd(),s2=rnd();
   var x2=eF[0]+(eR[0]-eF[0])*t2,y2=eF[1]+(eR[1]-eF[1])*t2;
   var xx=x2+(apex[0]-x2)*s2,yy=y2+(apex[1]-y2)*s2;
   line(xx,yy,xx+7,yy+13,3,C(["#a5763a","#75502a","#c08c46","#5f6b4a"][Math.floor(rnd()*4)]));
 }
 // thatch layer bands
 for(var k=1;k<=4;k++){var f=k/5;
   line(eL[0]+(apex[0]-eL[0])*f,eL[1]+(apex[1]-eL[1])*f,eF[0]+(apex[0]-eF[0])*f,eF[1]+(apex[1]-eF[1])*f,5,C("#8a5f2e"));
   line(eF[0]+(apex[0]-eF[0])*f,eF[1]+(apex[1]-eF[1])*f,eR[0]+(apex[0]-eR[0])*f,eR[1]+(apex[1]-eR[1])*f,5,C("#5e4020"));
 }
 // moss on roof left/top
 for(i=0;i<14;i++){var mx=130+rnd()*150,my=200+rnd()*130;if(inPoly(mx,my,roofL))leafCluster(mx,my,17,["#4a7d33","#6fbf4a","#2c5c26"]);}
 // chimney on right roof
 var chim=[[322,300],[364,322],[364,238],[322,216]];
 poly(chim,C("#a85f4a"));texture(chim,["#c47a5c","#8f4c3a","#d99a7a"],90,5,9);outline(chim,5,OUT);
 poly([[314,218],[372,246],[380,232],[322,204]],C("#6e6a63"));outline([[314,218],[372,246],[380,232],[322,204]],4,OUT);
 rect(330,208,34,10,C("#3a3230"));
 // eave shadow + outlines
 line(eL[0],eL[1],eF[0],eF[1],9,C("#6e4a22"));line(eF[0],eF[1],eR[0],eR[1],9,C("#4a3016"));
 outline(roofL,6,OUT);outline(roofR,6,OUT);
 line(128,358,128,522,7,OUT);line(384,358,384,522,7,OUT);
 line(128,522,256,586,7,OUT);line(256,586,384,522,7,OUT);
 ellipse(apex[0],apex[1],10,10,C("#8a5f2e"));ellipse(apex[0]-3,apex[1]-3,4,4,C("#f0c06a"));
 // stone step + grass tufts (no ground patch)
 poly([[196,586],[256,616],[316,586],[256,562]],C("#a8a29a"));outline([[196,586],[256,616],[316,586],[256,562]],5,OUT);
 texture([[196,586],[256,616],[316,586],[256,562]],["#c2bcb0","#8d877d"],50,4,8);
 for(i=0;i<30;i++){var gx=96+rnd()*320,gy=560+rnd()*52;if(gy>586-Math.abs(gx-256)*0.28)continue;for(var b=0;b<5;b++)line(gx,gy,gx-8+b*4,gy-14-rnd()*10,3,C(["#3f7d2e","#6fbf4a","#2c5c26"][b%3]));if(rnd()<0.35)ellipse(gx,gy-16,4,4,C("#ffffff"));}
 return buf;
}

// ---------- SANCTUARY SHRINE ----------
function shrine(){
 buf=new Uint8Array(W*H*4); rnd=RNG(4242);
 function diamond(cx,cy,rx,ry,top,left,right,depth){
   poly([[cx-rx,cy],[cx,cy+ry],[cx,cy+ry+depth],[cx-rx,cy+depth]],C(left));
   poly([[cx,cy+ry],[cx+rx,cy],[cx+rx,cy+depth],[cx,cy+ry+depth]],C(right));
   var topP=[[cx,cy-ry],[cx+rx,cy],[cx,cy+ry],[cx-rx,cy]];
   poly(topP,C(top));texture(topP,["#ffffff","#e8e2d4","#cfd8d2"],90,4,8);outline(topP,5,OUT);
   line(cx-rx,cy+depth,cx,cy+ry+depth,5,OUT);line(cx,cy+ry+depth,cx+rx,cy+depth,5,OUT);
 }
 diamond(256,548,196,72,"#e9e4d8","#b9b2a2","#77837f",26); // bottom step, front tip y=646->clip, pivot 620 inside
 diamond(256,528,168,62,"#f2ecdf","#c6bfae","#87938e",22);
 diamond(256,510,140,52,"#faf5e8","#d2c9b6","#97a49e",20);
 // interior backdrop arch
 var arch=[];arch.push([186,548]);arch.push([186,352]);
 for(var i=0;i<=16;i++){var a=Math.PI-(i/16)*Math.PI;arch.push([256+70*Math.cos(a),352-58*Math.sin(a)]);}
 arch.push([326,548]);
 poly(arch,C("#12333a"));texture(arch,["#1a4550","#0d272e","#2a5a63"],220,3,6);
 outline(arch,6,C("#c9a24a"));
 for(i=0;i<40;i++){var sx=196+rnd()*120,sy=310+rnd()*220;if(inPoly(sx,sy,arch)){px(sx,sy,C("#ffe9a8"));px(sx+2,sy,C("#ffe9a8"));px(sx,sy+2,C("#ffe9a8"));}}
 // back columns (darker)
 function column(cx,topY,botY,w,dark){
   rect(cx-w/2,topY,w,botY-topY,C(dark?"#a9b3ac":"#e9e4d8"));
   rect(cx-w/2,topY,w*0.30,botY-topY,C(dark?"#c2cbc2":"#ffffff"));
   rect(cx+w*0.18,topY,w*0.32,botY-topY,C(dark?"#6f7f7c":"#9fb0a8"));
   for(var fx=-0.28;fx<=0.3;fx+=0.19)line(cx+fx*w,topY+8,cx+fx*w,botY-8,3,C(dark?"#87938e":"#c6bfae"));
   rect(cx-w/2-7,topY-16,w+14,18,C(dark?"#b9b2a2":"#f2ecdf"));rect(cx-w/2-7,topY-16,w+14,5,C("#c9a24a"));
   rect(cx-w/2-7,botY-4,w+14,16,C(dark?"#b9b2a2":"#f2ecdf"));rect(cx-w/2-7,botY+7,w+14,5,C("#c9a24a"));
   line(cx-w/2,topY,cx-w/2,botY,5,OUT);line(cx+w/2,topY,cx+w/2,botY,5,OUT);
   texture([[cx-w/2,topY],[cx+w/2,topY],[cx+w/2,botY],[cx-w/2,botY]],["#ffffff","#d8d2c2","#aebbb2"],22,3,5);
 }
 column(214,338,540,30,true);column(298,338,540,30,true);
 // pedestal + basin
 poly([[226,548],[286,548],[276,486],[236,486]],C("#d2c9b6"));outline([[226,548],[286,548],[276,486],[236,486]],5,OUT);
 poly([[256,548],[286,548],[276,486],[256,486]],C("#97a49e"));
 ellipse(256,478,76,22,C("#8a7a52"));ellipse(256,472,76,22,C("#e9e4d8"));ellipse(256,472,62,16,C("#2a7f8c"));ellipse(238,468,26,7,C("#7fd4dc"));
 outline([[180,472],[256,494],[332,472]],4,OUT);
 // floating crystal
 for(i=0;i<26;i++){var ga=rnd()*6.283,gd=44+rnd()*36;dab(256+Math.cos(ga)*gd,392+Math.sin(ga)*gd*1.2,4,C("#bfe8e2"));}
 var crys=[[256,318],[286,368],[272,440],[256,462],[240,440],[226,368]];
 poly(crys,C("#eafcff"));
 poly([[256,318],[286,368],[256,462]],C("#bfe3ea"));
 poly([[256,318],[240,440],[256,462]],C("#ffffff"));
 line(256,318,256,462,4,C("#7fb3c2"));line(226,368,286,368,4,C("#7fb3c2"));
 outline(crys,6,C("#31565f"));
 ellipse(246,356,7,12,C("#ffffff"));
 // sparkles
 var sparks=[[206,340],[308,330],[322,420],[192,430]];
 for(i=0;i<sparks.length;i++){var s=sparks[i];line(s[0]-12,s[1],s[0]+12,s[1],4,C("#ffe9a8"));line(s[0],s[1]-12,s[0],s[1]+12,4,C("#ffe9a8"));}
 // front columns
 column(158,322,556,46,false);column(354,322,556,46,false);
 // navy banner on left column
 var banner=[[128,330],[176,330],[176,462],[152,438],[128,462]];
 poly(banner,C("#1d2f5e"));poly([[152,330],[176,330],[176,462],[152,438]],C("#16244a"));
 outline(banner,5,OUT);line(128,330,176,330,7,C("#c9a24a"));
 poly([[152,362],[168,388],[152,414],[136,388]],C("#ffffff"));poly([[152,362],[168,388],[152,414]],C("#bfe3ea"));
 for(i=0;i<5;i++)line(132+i*10,458,132+i*10,474,4,C("#c9a24a"));
 // entablature
 rect(112,282,288,34,C("#f2ecdf"));rect(256,282,144,34,C("#b9c2ba"));
 for(i=0;i<8;i++){rect(126+i*36,288,18,22,C(i%2?"#d2c9b6":"#c9a24a"));}
 rect(112,282,288,6,C("#c9a24a"));rect(112,310,288,6,C("#8a7a52"));outline([[112,282],[400,282],[400,316],[112,316]],6,OUT);
 // pediment (broken right notch)
 var ped=[[100,284],[412,284],[368,238],[384,224],[256,168]];
 poly(ped,C("#faf5e8"));poly([[256,168],[384,224],[368,238],[412,284],[256,284]],C("#c3cec4"));
 var inner=[[140,272],[372,272],[256,192]];poly(inner,C("#e3dccb"));poly([[256,192],[372,272],[256,272]],C("#aebbb2"));
 outline(ped,7,OUT);outline(inner,5,C("#8a7a52"));
 ellipse(256,246,20,20,C("#c9a24a"));ellipse(256,246,13,13,C("#ffe9a8"));
 poly([[256,228],[266,246],[256,264],[246,246]],C("#ffffff"));
 texture(ped,["#ffffff","#e8e2d4","#cfd8d2"],60,3,6);
 // vines + flowers on columns/base
 for(i=0;i<20;i++){var vx=(rnd()<0.5?138+rnd()*40:334+rnd()*40),vy=330+rnd()*210;leafCluster(vx,vy,14,["#2c5c26","#3f7d2e","#6fbf4a"]);if(rnd()<0.5)ellipse(vx+8,vy-6,5,5,C("#ffffff"));}
 for(i=0;i<24;i++){var gx=84+rnd()*344,gy=556+rnd()*48;for(var b=0;b<5;b++)line(gx,gy,gx-8+b*4,gy-13-rnd()*9,3,C(["#3f7d2e","#6fbf4a","#2c5c26"][b%3]));if(rnd()<0.4)ellipse(gx,gy-15,4,4,C("#ffffff"));}
 // candles on steps
 var candles=[[150,574],[362,574],[196,596],[316,596]];
 for(i=0;i<candles.length;i++){var cd=candles[i];rect(cd[0]-6,cd[1]-18,12,18,C("#f2ecdf"));ellipse(cd[0],cd[1]-26,6,9,C("#ffca6a"));ellipse(cd[0],cd[1]-24,3,5,C("#fff3c4"));}
 // fallen marble chunk
 poly([[386,586],[438,570],[452,596],[404,610]],C("#d8d2c2"));outline([[386,586],[438,570],[452,596],[404,610]],5,OUT);
 line(400,584,436,592,4,C("#97a49e"));
 return buf;
}

function make(name,fn){
 var doc=app.open("/home/hatch/workspace/your_files/village-libresprite/seed512.png");
 var img=doc.sprite.layer(0).cel(0).image;
 img.putImageData(fn());
 doc.sprite.layer(0).name=name;
 doc.sprite.saveAs("/home/hatch/workspace/your_files/village-libresprite/"+name+".aseprite",false);
 doc.sprite.saveAs("/home/hatch/workspace/your_files/village-libresprite/"+name+".png",true);
 console.log("made "+name);
}
make("west_house_cottage_b_libre",cottage);
make("west_sanctuary_shrine_libre",shrine);
console.log("DONE");
