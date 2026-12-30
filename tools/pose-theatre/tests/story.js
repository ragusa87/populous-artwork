// contact sheet of the first two fights + long simulation
require('./shot')(async g=>{const r=await g.evaluate(()=>{const cv=document.createElement('canvas'),el=document.getElementById('big');__t.setPlay(false);let log=[],n=0,prev='',shots=[],over=0,bad=0,t=0,start=0;
const W=400,H=200;cv.width=W*5;cv.height=H*9;const x=cv.getContext('2d');let k=0,lastShot=-9;
for(let i=0;i<24*170;i++){const P=__t.big.p[0],nn=__t.big.n;__fast(1/24);t+=1/24;const q=__t.big.p[0];if(__t.big.n!==nn){log.push('fight '+nn+' lasted '+(t-start).toFixed(1));start=t}
const c=(q.cap||'')+(q.text?' / '+q.text:'');if([q.A,q.B].some(a=>!isFinite(a.g.position.x)||Math.abs(a.g.position.x)>3.7))bad++;if(c!==prev){log.push(t.toFixed(2)+' '+c);prev=c}
if(k<45&&__t.big.n<1&&t-lastShot>=(q.state==='idle'||q.state==='hit'||q.state==='step'?.4:.33)){lastShot=t;__t.drawBig(0);x.drawImage(el,(k%5)*W,(k/5|0)*H,W,H);x.fillStyle='#000';x.font='13px sans-serif';x.fillText(t.toFixed(1)+' '+c,(k%5)*W+4,(k/5|0)*H+H-6);k++}}
return[log,bad,cv.toDataURL('image/jpeg',.85)]});console.log(r[0].filter(l=>/lasted|taunt|dies|cheers|charge/.test(l)).join('\n'),'\nbad',r[1]);require('fs').writeFileSync('st.jpg',Buffer.from(r[2].split(',')[1],'base64'))},{vp:{width:1240,height:900}})
