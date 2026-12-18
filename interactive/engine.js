const Y0=2027,Y1=2050,NY=Y1-Y0+1;
function rng(seed){let a=seed>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function normals(N,n,seed){const r=rng(seed),z=new Float64Array(N*n);for(let i=0;i<z.length;i+=2){const u=Math.max(r(),1e-12),v=r(),R=Math.sqrt(-2*Math.log(u));z[i]=R*Math.cos(2*Math.PI*v);if(i+1<z.length)z[i+1]=R*Math.sin(2*Math.PI*v)}return z}
function traj(s){const m=[],a=[];let cum=3;for(let t=Y0;t<=Y1;t++){cum+=(s.lab/400)*Math.pow(s.price,t-2026);m.push(s.m0*Math.pow(cum/3,s.beta));const tm=2031-2.5*Math.log2(s.cust/30);a.push(0.15+0.8/(1+Math.exp(-(t-tm)/2)))}return{m,a}}
// P rows: [id,name,cl,H0,S0,tau,smax,scale,sig,V,claimed]
function simulate(D0,s,Z,N){const P=D0.p,n=P.length,E=D0.e,{m,a}=traj(s);
 const out=new Float64Array(N*n);const adj=Array.from({length:n},()=>[]);for(const [j,k,w] of E)adj[j].push([k,w]);
 const H=new Float64Array(n),cap=new Float64Array(n);
 for(let i=0;i<n;i++){const p=P[i],ex=s.extra[i]||0,ratio=(p[4]+ex)/p[4];H[i]=p[3]*Math.min(Math.pow(ratio,0.6),5);cap[i]=p[6]*Math.sqrt(s.auto)*Math.min(Math.pow(ratio,0.3),3)}
 const D=new Float64Array(n),acc=new Float64Array(n),done=new Uint8Array(n),nw=[];
 for(let d=0;d<N;d++){for(let i=0;i<n;i++){const p=P[i];acc[i]=0;if(p[10]){done[i]=1;out[d*n+i]=2026}else{done[i]=0;D[i]=p[7]*Math.exp(p[8]*Z[d*n+i]);out[d*n+i]=2100}}
  for(let y=0;y<NY;y++){nw.length=0;for(let i=0;i<n;i++){if(done[i])continue;const sh=s.sim?s.sim*Math.sqrt(P[i][5])/(1+Math.exp(-(Y0+y-(s.simMid||2033))/2)):0;const sp=Math.min(1+P[i][5]*a[y]*(m[y]-1),cap[i]/(1-sh));acc[i]+=H[i]*sp;if(acc[i]>=D[i]){done[i]=1;out[d*n+i]=Y0+y;nw.push(i)}}
   for(const j of nw)for(const [k,w] of adj[j])D[k]*=(1-w)}}
 return out}
function summarize(D0,T,N,r){const n=D0.p.length,res=[];const curve=new Float64Array(NY);let pv=0;
 for(let i=0;i<n;i++){const col=[];let c35=0,c50=0,ey=0,v=0;for(let d=0;d<N;d++){const t=T[d*n+i];col.push(t);if(t<=2035)c35++;if(t<=2050)c50++;ey+=Math.min(t,2051);if(t<=2050)v+=Math.exp(-r*(t-2026))}
  col.sort((x,y)=>x-y);const med=col[Math.floor(N/2)];res.push({p35:c35/N,p50:c50/N,ey:ey/N,med,pv:D0.p[i][9]*v/N});pv+=D0.p[i][9]*v/N;
  if(!D0.p[i][10])for(let y=0;y<NY;y++){let c=0;for(let d=0;d<N;d++)if(T[d*n+i]<=Y0+y)c++;curve[y]+=c/N}}
 return{res,curve,pv}}
if(typeof module!=='undefined')module.exports={simulate,summarize,normals,traj};
