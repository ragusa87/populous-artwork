// The game's pictures of one unit, from its .glb: node bake/bake.js bake/shaman.json <out folder> [pose,pose]
// Writes <kind>.png (all pictures packed), <kind>.txt (where each one is, format "unit-atlas 1") and <kind>_check.png (to look at).
// Same rules as the game project's unit-baker: 8 directions, seen 30 degrees from above, 4 pixels per base pixel, a unit 34 base
// pixels high, feet on the anchor, hard edges, dark outline. No water, ring or ripple is drawn on a drowning unit.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [cf,out,only]=process.argv.slice(2);if(!out){console.error('node bake/bake.js <unit.json> <out folder> [pose,pose]');process.exit(2)}
const cfg=JSON.parse(fs.readFileSync(cf)),here=p=>path.resolve(path.dirname(cf),p),moves=JSON.parse(fs.readFileSync(path.join(__dirname,'../export/moves.json'))).moves,by=Object.fromEntries(moves.map(m=>[m.name,m]));
const three=process.env.THREE;if(!three)throw Error('THREE: path of three.min.js 0.147 inside its npm package');
let L=Object.entries(cfg.poses).map(([pose,n])=>{if(!by[n])throw Error('no movement '+n);return{pose,...by[n],pose}});
// the return that follows a fight move is a pose of its own
for(const m of[...L]){const r=m[cfg.armed?'then_armed':'then']||(cfg.armed&&m.then);if(r&&by[r]&&!L.find(x=>x.pose===m.pose+'_return'))L.push({...by[r],pose:m.pose+'_return'})}
if(only){const o=only.split(',');L=L.filter(m=>o.includes(m.pose))}if(!L.length)throw Error('no pose to draw');
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),g=await b.newPage();g.on('pageerror',e=>{console.error(e.message);process.exitCode=1});
await g.setContent('<html></html>');await g.addScriptTag({path:three});await g.addScriptTag({path:path.join(path.dirname(three),'../examples/js/loaders/GLTFLoader.js')});
const t0=Date.now(),r=await g.evaluate(async({b64,cfg,L})=>{const T=THREE,W=480,H=384,FX=240,FY=296,OUT=[30,18,10,255];
 const buf=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)).buffer,G=await new Promise((k,e)=>new T.GLTFLoader().parse(buf,'',k,e)),sc=new T.Scene(),root=new T.Group();root.add(G.scene);sc.add(root);
 sc.add(new T.HemisphereLight(0xffffff,0xb8a898,.62));const d=new T.DirectionalLight(0xffffff,.85);d.position.set(-3,6,5);sc.add(d);
 // hold: {pose: thing, list of things or null (nothing in the hands); "*": in every other pose}. A thing: glb, joint, at, scale, turn;
 // upright: flames stay up; until: gone after this part of the movement (thrown), growing until then
 const props={};for(const[pose,hs]of Object.entries(cfg.hold||{})){props[pose]=[];for(const h of hs?[].concat(hs):[]){const g=(await new Promise((k,e)=>new T.GLTFLoader().parse(Uint8Array.from(atob(h.b64),c=>c.charCodeAt(0)).buffer,'',k,e))).scene,j=G.scene.getObjectByName(h.joint);if(!j)throw Error('no joint '+h.joint);g.visible=false;if(h.at)g.position.set(...h.at);j.add(g);props[pose].push({g,h})}}
 // book: a thing with a hinge, placed image by image by a track (export/book.json): from the hips, place, turn, how closed
 let bk=null;if(cfg.book){bk=(await new Promise((k,e)=>new T.GLTFLoader().parse(Uint8Array.from(atob(cfg.book.b64),c=>c.charCodeAt(0)).buffer,'',k,e))).scene;bk.traverse(o=>{o.frustumCulled=false});G.scene.add(bk)}
 const held=(m,u)=>{if(bk){const l=cfg.book.track[m.name];bk.visible=!!l;if(l){const f=Math.min(u,1)*(l.length-1),i=Math.floor(f),A=l[i],E=l[Math.min(i+1,l.length-1)],v=A.map((a,k)=>a+(E[k]-a)*(f-i));bk.position.set(v[0],v[1],v[2]).add(G.scene.getObjectByName('hips').position);bk.quaternion.set(v[3],v[4],v[5],v[6]).normalize();for(const[n,s]of[['coverL',1],['coverR',-1]])bk.getObjectByName(n).rotation.set(0,-s*v[7]*Math.PI/2,0)}}const P=props[m.pose]||props['*']||[];for(const k in props)for(const{g}of props[k])g.visible=false;for(const{g,h}of P){g.visible=h.until==null||u<h.until;g.scale.setScalar((h.scale||1)*(h.until==null?1:.35+.65*u/h.until));const w=(h.turn||{})[m.pose.replace('_return','')];g.quaternion.identity();if(w)g.quaternion.setFromAxisAngle(new T.Vector3(Math.cos(w[1]*Math.PI/180),Math.sin(w[1]*Math.PI/180),0),w[0]*Math.PI/180); // turn: tilted in the hand, so that it does not go through the head
  if(h.upright){root.updateMatrixWorld(true);g.parent.getWorldQuaternion(g.quaternion).invert().multiply(root.quaternion).multiply(new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),u*6.283))}}};
 const names=new Set();G.scene.traverse(o=>{if(!o.isMesh)return;o.frustumCulled=false;names.add(o.material.name);if(cfg.tribe.includes(o.material.name)){o.material=o.material.clone();const im=o.material.map&&o.material.map.image;
  if(!im||!cfg.tribe_hue){o.material.map=null;o.material.color.setRGB(.75,0,.75).convertSRGBToLinear();return}
  // only the tribe colour of the texture turns to the key hue (pink, 300 degrees), its shading kept: the trim stays as painted
  const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d');x.drawImage(im,0,0);const I=x.getImageData(0,0,c.width,c.height),p=I.data,[h0,h1]=cfg.tribe_hue;
  for(let i=0;i<p.length;i+=4){const r=p[i],g=p[i+1],b=p[i+2],M=Math.max(r,g,b),d=M-Math.min(r,g,b);if(d<M*.18)continue;const h=((M===r?(g-b)/d+6:M===g?(b-r)/d+2:(r-g)/d+4)*60)%360;if(h<h0||h>h1)continue;p[i]=p[i+2]=Math.min(255,M*1.15);p[i+1]=Math.max(0,M-Math.max(d,M*.6))}
  x.putImageData(I,0,0);const t=new T.CanvasTexture(c);t.flipY=o.material.map.flipY;t.encoding=T.sRGBEncoding;o.material.map=t}});
 const miss=cfg.tribe.filter(n=>!names.has(n));if(miss.length)throw Error('no material '+miss+' (there are: '+[...names]+')');
 const rr=new T.WebGLRenderer({antialias:false,alpha:true,preserveDrawingBuffer:true});rr.outputEncoding=T.sRGBEncoding;rr.setPixelRatio(1);rr.setSize(W,H);rr.setClearColor(0,0);
 const px=4*34/cfg.head,cam=new T.OrthographicCamera(-FX/px,(W-FX)/px,FY/px,-(H-FY)/px,.1,80),a=Math.PI/6;cam.position.set(0,Math.sin(a)*30,Math.cos(a)*30);cam.lookAt(0,0,0);
 const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d',{willReadFrequently:true}),mx=new T.AnimationMixer(G.scene),fr=[],warn=[];const hips=G.scene.getObjectByName('hips');const k0=hips.position.y/.8;
 for(const m of L){const A=G.animations.find(q=>q.name===m.name);if(!A)throw Error('no clip '+m.name);mx.stopAllAction();const act=mx.clipAction(A);act.play();const n=m.pictures,D=A.duration,water=m.pose==='drown'?.32*k0:0;root.position.y=-water;let edge=0;
  for(let dir=0;dir<8;dir++)for(let f=0;f<n;f++){const t=m.name.startsWith('return__')?D*(f+1)/(n+1):m.loop?D*f/n:n>1?D*f/(n-1):0;mx.setTime(Math.min(t,D-1e-4));root.rotation.y=dir*Math.PI/4;held(m,t/D);rr.render(sc,cam);x.clearRect(0,0,W,H);x.drawImage(rr.domElement,0,0);const I=x.getImageData(0,0,W,H),p=I.data;
   for(let i=3;i<p.length;i+=4){if(p[i]<128)p[i-3]=p[i-2]=p[i-1]=p[i]=0;else p[i]=255}
   if(water)p.fill(0,FY*W*4); // under water: not drawn, and nothing at the water line
   const s=new Uint8Array(W*H);for(let i=0;i<s.length;i++)s[i]=p[i*4+3]?1:0;let l=FX,tp=FY,r=FX+1,bt=FY+1;
   for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=y*W+X;let on=s[i];if(on&&(X<3||y<3||X>W-4||y>H-4))edge++;if(!on&&!(water&&y>=FY)){for(let v=-2;v<=2&&!on;v++)for(let u=-2;u<=2;u++)if(u*u+v*v<=5&&X+u>=0&&X+u<W&&y+v>=0&&y+v<H&&s[i+v*W+u]){on=1;p.set(OUT,i*4);break}}if(on){l=Math.min(l,X);r=Math.max(r,X+1);tp=Math.min(tp,y);bt=Math.max(bt,y+1)}}
   x.putImageData(I,0,0);const o=document.createElement('canvas');o.width=r-l;o.height=bt-tp;o.getContext('2d').drawImage(c,-l,-tp);fr.push({pose:m.pose,dir,f,w:r-l,h:bt-tp,ox:FX-l,oy:FY-tp,o})}
  if(edge)warn.push(m.pose+': the body goes out of the '+W+' x '+H+' cell');}
 // pack: tallest first, on shelves 2048 wide
 const WW=2048;let X=0,Y=0,S=0;[...fr].sort((a,b)=>b.h-a.h||b.w-a.w).forEach(q=>{if(X+q.w>WW){X=0;Y+=S;S=0}q.x=X;q.y=Y;X+=q.w;S=Math.max(S,q.h)});const at=document.createElement('canvas');at.width=WW;at.height=Y+S;const ax=at.getContext('2d');fr.forEach(q=>ax.drawImage(q.o,q.x,q.y));
 // to look at: 8 directions of the middle picture, then the pictures seen from the front quarter; last, real size
 const cw=150,ch=190,N=14,ck=document.createElement('canvas');ck.width=cw*(8+N);ck.height=L.length*ch;const z=ck.getContext('2d');z.fillStyle='#86a05a';z.fillRect(0,0,ck.width,ck.height);z.font='14px sans-serif';
 L.forEach((m,j)=>{const put=(q,i)=>{z.save();z.beginPath();z.rect(i*cw,j*ch,cw,ch);z.clip();z.drawImage(q.o,i*cw+cw/2-q.ox,j*ch+ch-24-q.oy);z.restore()};const F=fr.filter(q=>q.pose===m.pose);for(let d=0;d<8;d++)put(F.find(q=>q.dir===d&&q.f===m.pictures>>1),d);F.filter(q=>q.dir===1).slice(0,N).forEach((q,i)=>put(q,8+i));z.fillStyle='#201008';z.fillText(m.pose+', '+m.pictures+' pictures',4,j*ch+15)});
 return{png:at.toDataURL(),check:ck.toDataURL(),warn,n:fr.length,h:at.height,txt:'unit-atlas 1\n# pose dir frame x y width height feet_x feet_y\n'+fr.map(q=>[q.pose,q.dir,q.f,q.x,q.y,q.w,q.h,q.ox,q.oy].join(' ')).join('\n')+'\n'}},{b64:fs.readFileSync(here(cfg.glb)).toString('base64'),cfg:{tribe:[],...cfg,book:cfg.book&&{b64:fs.readFileSync(here(cfg.book.glb)).toString('base64'),track:JSON.parse(fs.readFileSync(here(cfg.book.track)))},hold:Object.fromEntries(Object.entries(cfg.hold||{}).map(([k,hs])=>[k,hs&&[].concat(hs).map(h=>({...h,turn:h.turn&&JSON.parse(fs.readFileSync(here(h.turn))).turn,b64:fs.readFileSync(here(h.glb)).toString('base64')}))]))},L});
await b.close();const w=(n,d)=>fs.writeFileSync(path.join(out,n),d),im=s=>Buffer.from(s.split(',')[1],'base64');w(cfg.kind+'.png',im(r.png));w(cfg.kind+'.txt',r.txt);w(cfg.kind+'_check.png',im(r.check));r.warn.forEach(x=>console.log('WARNING',x));
console.log(`${r.n} pictures, 2048 x ${r.h}, ${(im(r.png).length/1e6).toFixed(2)} MB, ${((Date.now()-t0)/1000).toFixed(0)} s`)})().catch(e=>{console.error(e.message);process.exit(1)});
