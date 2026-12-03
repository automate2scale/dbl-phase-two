// Minimal stand-in for Motion's `kit` runtime, so the domino scenes run inside the film page.
// Each scene gets its own shadow-DOM stage (1920x1080) so its CSS never meets the film's CSS.
(function(){
const cl=x=>Math.max(0,Math.min(1,x));
const eo=x=>1-Math.pow(1-cl(x),3), ei=x=>Math.pow(cl(x),3);
const eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eob=(x,s)=>{x=cl(x);s=s==null?1.70158:s;const c3=s+1;return 1+c3*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const seg=(t,a,b)=>cl((t-a)/(b-a)), lerp=(a,b,q)=>a+(b-a)*q;
function rng(seed){let a=seed>>>0||1;return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function h(html){const tp=document.createElement('template');tp.innerHTML=html.trim();return tp.content.firstElementChild}
class Camera{constructor(el){this.el=el;this.k=[{t:0,cx:960,cy:540,z:1}];el.style.transformOrigin='0 0'}
 set(k){this.k=k}
 apply(t){const k=this.k;let a=k[0],cx=a.cx,cy=a.cy,z=a.z;
  if(t>=k[k.length-1].t){const e=k[k.length-1];cx=e.cx;cy=e.cy;z=e.z}
  else for(let i=1;i<k.length;i++){if(t<k[i].t){const p=k[i-1],n=k[i],q=(n.ease||eio)((t-p.t)/(n.t-p.t));cx=lerp(p.cx,n.cx,q);cy=lerp(p.cy,n.cy,q);z=lerp(p.z,n.z,q);break}}
  this.el.style.transform=`translate(${960-cx*z}px,${540-cy*z}px) scale(${z})`}}
function words(el){if(el._w)return el._w;const out=[];const walk=n=>{for(const c of [...n.childNodes]){if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);const f=document.createDocumentFragment();for(const p of parts){if(!p)continue;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));continue}const s=document.createElement('span');s.textContent=p;s.style.display='inline-block';f.appendChild(s);out.push(s)}c.replaceWith(f)}else if(c.nodeType===1)walk(c)}};walk(el);el._w=out;return out}
const TextFx={fadeFromRight(el,t,t0){const w=words(el);w.forEach((s,i)=>{const q=eo(seg(t,t0+i*.06,t0+i*.06+.5));s.style.opacity=q;s.style.transform=`translateX(${(1-q)*34}px)`})}};
function count(el,t,t0,t1,o){if(el._orig==null)el._orig=el.textContent;const m=el._orig.match(/^(\D*)([\d,\.]+)(.*)$/);if(!m)return;const tgt=parseFloat(m[2].replace(/,/g,'')),from=o&&o.from!=null?o.from:0;const v=from+(tgt-from)*eo(seg(t,t0,t1));const s=m[2].includes(',')?Math.round(v).toLocaleString('en-US'):String(Math.round(v));el.textContent=m[1]+s+m[3]}
const defs={};
window.kit={cl,clamp01:cl,eo,ei,eio,eob,seg,lerp,rng,h,Camera,TextFx,count,stage:null,
 scene(id,d){defs[id]=d},score(){},scenes(){return Object.keys(defs)},
 mount(id,host,css){const root=host.attachShadow({mode:'open'});root.innerHTML=`<style>${css}</style><div id="stage" style="position:absolute;inset:0;width:1920px;height:1080px;overflow:hidden"></div>`;
  const d=defs[id];if(!d)throw new Error('no scene '+id);const inst=Object.create(d);kit.stage=root.getElementById('stage');d.init.call(inst,kit);inst._st=kit.stage;return inst}};
})();
