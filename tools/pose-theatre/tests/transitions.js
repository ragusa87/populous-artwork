// what do transitions change once drawn as pictures? sizes in base pixels (unit = 34 high), at the game's picture rate
require('./shot')(async g=>{const r=await g.evaluate(()=>{const out=[],q=(a,p)=>a.length?a.sort((x,y)=>x-y)[Math.min(a.length-1,Math.floor(a.length*p))].toFixed(1):'-';__t.opt.view='game';
for(const tr of['off','game','on']){__t.opt.trans=tr;document.getElementById('match-story').click();const J={cut:[],inside:[]},slip={n:0,d:0},by={};const L=new Map();
for(let i=0;i<24*150;i++){__fast(1/24);for(const a of[__t.big.p[0].A,__t.big.p[0].B]){const l=L.get(a)||{};
 if(tr==='on'&&a.F&&l.F)a.F.forEach((f,k)=>{if(f.m===0&&l.F[k].m===0){slip.n++;slip.d+=Math.hypot(f.p.x-l.F[k].x,f.p.z-l.F[k].z)}});
 const n0=a.n;a.picture(1/24);if(a.n!==n0){a.g.updateMatrixWorld(true);const P=[4,7,10,13,16].map(b=>a.g.worldToLocal(a.bones[b].getWorldPosition(new THREE.Vector3())));if(l.P){const m=Math.max(...P.map((p,k)=>p.distanceTo(l.P[k])))*21;const ch=l.c!==a.clip,tail=a.fade>0||a.clip.pose==='_return'||l.c.pose==='_return';(ch||tail?J.cut:J.inside).push(m);if(ch){const k=l.c.pose+' > '+a.clip.pose;(by[k]||=[]).push(m)}}l.P=P;l.c=a.clip}
 l.F=a.F?.map(f=>({m:f.m,x:f.p.x,z:f.p.z}));L.set(a,l);a.apply(0)}}
out.push(tr+': change of pose median '+q(J.cut,.5)+' p90 '+q(J.cut,.9)+' max '+q(J.cut,1)+' px | inside a pose median '+q(J.inside,.5)+' p90 '+q(J.inside,.9)+' max '+q(J.inside,1)+' | planted feet moved '+slip.d.toFixed(2)+' m');
out.push('   '+Object.entries(by).map(([k,v])=>[k,+q(v,1)]).sort((a,b)=>b[1]-a[1]).slice(0,12).map(x=>x.join(' ')).join(', '))}return out.join('\n')});console.log(r)})
