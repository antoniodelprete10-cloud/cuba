import*as T from'three';import Cono from'three-conic-polygon-geometry';import{feature}from'topojson-client';import MONDO from'./dati/mondo.json';import{geoCircle}from'd3-geo';import{PAESI}from'./paesi.js';import{STATI,EXTRA,TAPPE}from'./dati.js';
const Q=s=>document.querySelector(s),A0=1917,A1=2026,R=100,par=new URLSearchParams(location.search),rid=matchMedia('(prefers-reduced-motion:reduce)').matches;
const palco=Q('#palco'),tela=Q('#c'),nomi=Q('#nomi'),schede=[...document.querySelectorAll('.sch')];
const S=STATI.map(([n,da,a,k,ll])=>({n,da,a,k:k.split(' '),ll}));const per={};
S.forEach((s,i)=>s.k.forEach(k=>per[k]={da:s.da,a:s.a,i}));for(const k in EXTRA)per[k]={da:EXTRA[k][0],a:S[EXTRA[k][1]].a,i:EXTRA[k][1]};
const conta=y=>S.filter(s=>s.da<=y&&y<s.a).length;
let ren;try{ren=new T.WebGLRenderer({canvas:tela,antialias:true,alpha:true})}catch(e){}
if(par.has('senza'))ren=null;const GL=!!ren;if(!GL){ren={setPixelRatio(){},setSize(){},render(){}};document.documentElement.classList.add('senza')}
avvia();
function avvia(){
const sc=new T.Scene,cam=new T.PerspectiveCamera(28,1,10,2000),G=new T.Group;sc.add(G);
sc.add(new T.AmbientLight(0xffffff,1.5));const l=new T.DirectionalLight(0xffffff,2.6);l.position.set(-160,190,260);sc.add(l);const l2=new T.DirectionalLight(0x5fd0ff,1.1);l2.position.set(260,-60,-40);sc.add(l2);
G.add(new T.Mesh(new T.SphereGeometry(R*.992,72,48),new T.MeshPhongMaterial({color:0x0c2a38,specular:0x12303c,shininess:12})));
const pt=(lon,lat,r)=>{const f=(90-lat)*Math.PI/180,t=(90-lon)*Math.PI/180;return new T.Vector3(r*Math.sin(f)*Math.cos(t),r*Math.cos(f),r*Math.sin(f)*Math.sin(t))};
{const v=[];for(let o=-180;o<180;o+=20)for(let a=-80;a<80;a+=4)v.push(pt(o,a,R*.994),pt(o,a+4,R*.994));for(let a=-60;a<=60;a+=20)for(let o=-180;o<180;o+=4)v.push(pt(o,a,R*.994),pt(o+4,a,R*.994));G.add(new T.LineSegments(new T.BufferGeometry().setFromPoints(v),new T.LineBasicMaterial({color:0x3c7c94,transparent:true,opacity:.28})))}
const aura=new T.Mesh(new T.SphereGeometry(R*1.17,64,48),new T.ShaderMaterial({transparent:true,side:T.BackSide,depthWrite:false,blending:T.AdditiveBlending,uniforms:{c:{value:new T.Color(0x3ba9cf)}},vertexShader:'varying vec3 n;varying vec3 p;void main(){n=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*vec4(position,1.);p=normalize(-m.xyz);gl_Position=projectionMatrix*m;}',fragmentShader:'uniform vec3 c;varying vec3 n;varying vec3 p;void main(){float a=pow(clamp(-dot(n,p)*2.05,0.,1.),2.6);gl_FragColor=vec4(c,a*.55);}'}));sc.add(aura);
const GR=new T.Color(0x67757d),RO=new T.Color(0xe3261b),EX=new T.Color(0x9a5f59),paesi=[],colpi=[];
const FF=feature(MONDO,MONDO.objects.m).features.filter(f=>f.geometry&&f.properties.k!='GRD');FF.push({properties:{k:'GRD'},geometry:geoCircle().center([-61.68,12.11]).radius(.55).precision(20)()});
for(const f of FF){const k=f.properties.k,g=new T.Group,m=new T.MeshLambertMaterial({color:GR.clone()}),bl=new T.LineBasicMaterial({color:0x14262e,transparent:true,opacity:.85});
 const pp=f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates,lv=[];
 for(const p of pp){const x=new T.Mesh(new Cono(p,R*.989,R,false,true,true,5),m);x.userData.k=k;g.add(x);if(per[k])colpi.push(x);for(const an of p)for(let i=0;i<an.length-1;i++)lv.push(pt(an[i][0],an[i][1],R*1.0015),pt(an[i+1][0],an[i+1][1],R*1.0015))}
 g.add(new T.LineSegments(new T.BufferGeometry().setFromPoints(lv),bl));G.add(g);paesi.push({k,g,m,bl,v:0,x:0,fl:0,...(per[k]||{da:1e5,a:1e5})})}
const pin=new T.Group;{const a=new T.Mesh(new T.RingGeometry(1.3,2,32),new T.MeshBasicMaterial({color:0xffffff,transparent:true,side:T.DoubleSide,depthWrite:false}));const b=new T.Mesh(new T.CircleGeometry(.95,24),new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide}));pin.add(a,b);pin.visible=false;G.add(pin)}
// Falce e martello secondo la norma sovietica del 1955: quadrato di lato 100, punta della falce al centro del lato alto,
// manici sulle diagonali verso gli angoli bassi, martello lungo tre quarti della diagonale
const FM=new T.Group,smalto=new T.MeshPhongMaterial({color:0xb80f08,emissive:0x330200,specular:0x6a2a20,shininess:55}),acciaio=new T.MeshPhongMaterial({color:0xaeb8bd,emissive:0x161b1e,specular:0xffffff,shininess:80});
const solido=(f,z,d)=>{const g=new T.ExtrudeGeometry(f,{depth:d,bevelEnabled:true,bevelThickness:1.1,bevelSize:.8,bevelOffset:-.8,bevelSegments:4,curveSegments:28});g.translate(0,0,z-d/2);const p=new T.Group;p.add(new T.Mesh(g,[smalto,acciaio]));FM.add(p);return p};
const falce=(()=>{const f=new T.Shape;f.moveTo(0,50);
 f.bezierCurveTo(24,44,45,25,45.5,1);f.bezierCurveTo(45.8,-22,28,-38.5,5,-38.5);f.bezierCurveTo(-7,-38.5,-17.5,-34,-23.6,-25.2);
 f.lineTo(-27.2,-28.8);f.bezierCurveTo(-31,-35,-36,-43.5,-41.5,-47.6);f.bezierCurveTo(-46.5,-51,-52.5,-45,-49.2,-40);f.bezierCurveTo(-45,-34.5,-36.6,-29.4,-30.6,-25.4);f.lineTo(-20.6,-13.8);
 f.bezierCurveTo(-15,-22.5,-7,-27,3,-27);f.bezierCurveTo(20,-27,31.6,-14,31.6,1.5);f.bezierCurveTo(31.6,20,17,37.5,0,50);return solido(f,-2.6,5)})();
const martello=(()=>{const f=new T.Shape,q=Math.SQRT1_2,P=(s,t)=>[q*(s-t),q*(s+t)],L=(s,t)=>f.lineTo(...P(s,t)),C=(...a)=>f.bezierCurveTo(...P(a[0],a[1]),...P(a[2],a[3]),...P(a[4],a[5]));
 f.moveTo(...P(-4.8,20));L(-18.5,20);L(-18.5,37.5);L(10.5,37.5);L(24,20.6);L(4.8,20);L(5.3,-64);C(5.3,-68.5,3,-70,0,-70);C(-3,-70,-5.3,-68.5,-5.3,-64);f.closePath();return solido(f,3.2,6)})();
const alone=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,60,40,.75)');g.addColorStop(.4,'rgba(220,30,20,.28)');g.addColorStop(1,'rgba(200,0,0,0)');x.fillStyle=g;x.fillRect(0,0,128,128);const s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,blending:T.AdditiveBlending}));s.scale.setScalar(190);s.position.z=-14;FM.add(s);return s})();
sc.add(FM);let nasc=0,copre=1,crollo=0,taglia=.13;const MO=pt(37.6,55.7,R*1.02),mp=new T.Vector3;
const ROS=new T.Color(0xb80f08),SPE=new T.Color(0x6b5552),lis=x=>x*x*(3-2*x),lim=x=>Math.max(0,Math.min(1,x));
// apre grande davanti al globo, poi sta su Mosca; alla fine dell'Urss torna, si spegne, si divide e si dissolve
function simbolo(t,dt){const via=1-Math.exp(-dt*2.4),apre=meta===0&&tap===0&&!gioca&&!partito&&(ultimo<.16),giu=anno>=1991?1:0;copre+=((apre?1:0)-copre)*via;crollo+=giu>crollo?Math.min(dt/4.4,giu-crollo):-Math.min(dt/.7,crollo-giu);taglia+=((meta===10?.36:.17)-taglia)*via;
 const g=Math.max(copre,giu&&crollo<1?lim(crollo*5):0),c=lis(g),spe=lis(lim((crollo-.16)/.24)),cad=lim((crollo-.36)/.64),k=cad*cad*(1.6-.6*cad),op=1-lis(lim((crollo-.5)/.46));nasc=c>.3&&op>.35;FM.visible=op>.01;if(!FM.visible){nasc=0;return}
 mp.copy(MO).applyMatrix4(G.matrixWorld);mp.y+=taglia*54;mp.z+=14;FM.position.set(mp.x*(1-c)+(larga?5:0)*c,mp.y*(1-c)+(larga?3:-2)*c,mp.z*(1-c)+R*1.62*c);FM.scale.setScalar(taglia*(1-c)+(larga?.96:.78)*c);
 FM.rotation.y=rid?0:Math.sin(t/1900)*.42*(1-spe)+(giu?0:(1-c)*c*1.6);FM.rotation.x=rid?0:Math.sin(t/2700)*.07*(1-spe);
 const tr=rid?0:Math.sin(t/26)*.5*Math.sin(Math.PI*lim((crollo-.24)/.16));martello.position.set(tr-40*k,-78*k,6*k);martello.rotation.set(.35*k,.5*k,.95*k);falce.position.set(-tr+38*k,-88*k,-10*k);falce.rotation.set(-.3*k,-.45*k,-.8*k);
 smalto.color.copy(ROS).lerp(SPE,spe);smalto.emissive.setRGB(.033*(1-spe),.001,0);for(const x of[smalto,acciaio]){x.opacity=op;const h=op<.995;if(x.alphaHash!==h){x.alphaHash=h;x.needsUpdate=true}}
 alone.material.opacity=(1-spe)*(.3+.2*c)*(rid?1:.88+.12*Math.sin(t/900))}
// etichette
const et=S.map(s=>{const d=document.createElement('span');d.className='nome';d.textContent=s.n;nomi.append(d);return{s,d,p:pt(...s.ll,R*1.035),o:0}});
// barre
const N=A1-A0+1,mx=25,sv=Q('#barre');let hb='';for(let i=0;i<N;i++){const y=A0+i,h=conta(y)/mx*46;hb+=`<rect data-y="${y}" x="${(i*1000/N).toFixed(2)}" y="${(50-h).toFixed(1)}" width="${(1000/N-1.6).toFixed(2)}" height="${h.toFixed(1)}"/>`}sv.innerHTML=hb;const rett=[...sv.children];
const pts=Q('#punti');TAPPE.forEach((t,i)=>{const b=document.createElement('button');b.type='button';b.style.left=(t[0]-A0+.5)/N*100+'%';b.setAttribute('aria-label',t[0]+', '+schede[i].dataset.t);b.title=t[0]+' · '+schede[i].dataset.t;b.onclick=()=>{ferma();vai(i)};pts.append(b)});
// stato
const nomeS=s=>s.da===1917&&anno<1922?'Russia sovietica':s.n;let partito=false;const vis={v:false};let anno=A0-1,tap=-1,meta=0,gioca=false,att=0,lon=45,lat=50,zo=1,L=[45,50,1],larga=false,man=0,da0=0,giro=0;
const cal=Q('#cal'),num=Q('#num'),con=Q('#conta b'),con2=Q('#conta span'),cur=Q('#cursore'),bt=Q('#play'),rng=Q('#anno');
function segna(y,secco){if(y===anno)return;const v=anno;anno=y;const via=document.createElement('div');if(!secco&&!rid&&v>=A0){via.className='via';via.textContent=v;cal.append(via);setTimeout(()=>via.remove(),420)}num.textContent=y;const c=conta(y);con.textContent=c;con2.textContent=c==1?'Stato comunista':'Stati comunisti';cur.style.left=(y-A0+.5)/N*100+'%';rng.value=y;rett.forEach((r,i)=>r.classList.toggle('su',A0+i<=y));
 paesi.forEach(p=>{const on=p.da<=y&&y<p.a;if(on&&p.v!==1)p.fl=1;p.v=on?1:(y>=p.a?.5:0)});et.forEach(x=>{const n=nomeS(x.s);if(x.d.textContent!==n)x.d.textContent=n});rigaElenco()}
const elenco=Q('#elenco'),voci=S.map(s=>{const b=document.createElement('button');b.type='button';b.textContent=s.n;b.onclick=()=>paese(s);elenco.append(b);return b});
function rigaElenco(){S.forEach((s,i)=>{voci[i].hidden=anno<s.da;voci[i].classList.toggle('ex',anno>=s.a);voci[i].textContent=nomeS(s)})}
function scheda(i){if(aperto>=0&&aperto!==i){app[aperto].hidden=true;aperto=-1}schede.forEach((s,j)=>s.classList.toggle('on',j===i));[...pts.children].forEach((b,j)=>b.classList.toggle('on',j===i));tap=i;tasto();const t=TAPPE[i];if(t&&t[2]){const p=pt(...t[2],R*1.05);pin.position.copy(p);pin.lookAt(G.localToWorld(p.clone().multiplyScalar(2)));pin.visible=true}else pin.visible=false;Q('#fili').style.opacity=t&&t[2]?1:0}
const bx=Q('#play span');function tasto(){bt.classList.toggle('va',gioca);bx.textContent=gioca?'Pausa':'Riproduzione automatica';bt.setAttribute('aria-pressed',gioca)}
let guida=false,prog=null,ultimo=-1,attivo=false;const cms=par.has('cms'),M=TAPPE.length,corsa=Q('#corsa'),fermo=Q('#fermo');
function vai(i){partito=true;muovi(i);if(attivo){prog={i:meta,t:performance.now()+2600};if(cms)parent.postMessage({sentinel:'radar-qn',type:'vai',p:meta/(M-1)},'*');else scrollTo({top:scrollY+corsa.getBoundingClientRect().top+(corsa.offsetHeight-fermo.offsetHeight)*meta/(M-1),behavior:rid?'auto':'smooth'})}}
// lo scroll guida gli anni: ogni tappa ha una sosta, tra una sosta e l'altra il calendario corre
function scorri(p){const x=p*(M-1);if(prog){const q=Math.abs(x-prog.i);if(q>.06&&performance.now()<prog.t)return;prog=null;ultimo=x;if(q<.3)return}
 if(Math.abs(x-ultimo)<.004)return;ultimo=x;if(x<.16)partito=false;if(gioca){if(Math.abs(x-meta)<.3)return;ferma()}
 const k=Math.min(M-2,Math.floor(x)),a=TAPPE[k][0],b=TAPPE[k+1][0],u=Math.max(0,Math.min(1,(x-k-.32)/.36)),v=u<.5?k:k+1,y=Math.round(a+(b-a)*u),c=u===0?k:u===1?k+1:b-a<2?v:-1;
 guida=true;if(meta!==v||tap!==c){L=[...TAPPE[v][1]];if(meta!==v)man=0}meta=v;segna(y,y-anno!==1);if(tap!==c)scheda(c)}
function muovi(i){guida=false;meta=Math.max(0,Math.min(TAPPE.length-1,i));L=[...TAPPE[meta][1]];man=0;if(anno<TAPPE[meta][0]-1&&anno>=A0-1&&!rid&&TAPPE[meta][0]-anno<40)scheda(-1);else{segna(TAPPE[meta][0]);scheda(meta)}att=0}
function ferma(){gioca=false;tasto()}
bt.onclick=()=>{partito=true;if(gioca)return ferma();gioca=true;tasto();if(tap===M-1){segna(A0,1);vai(0)}else if(tap>=0)vai(tap+1);else vai(meta)};
Q('#avanti').onclick=()=>{ferma();vai(tap<0?meta:Math.min(tap+1,TAPPE.length-1))};Q('#indietro').onclick=()=>{ferma();vai(Math.max(0,(tap<0?meta:tap)-1))};
const app=[...document.querySelectorAll('.ap')],NP=app.length-1;let aperto=-1,ripr=false;
function apri(i){const era=aperto>=0;if(era)app[aperto].hidden=true;else ripr=gioca;if(gioca)ferma();app[i].hidden=false;app[i].scrollTop=0;aperto=i;app[i].querySelector('.chiudi').focus({preventScroll:true})}
function chiudi(){if(aperto<0)return;const i=aperto;app[i].hidden=true;aperto=-1;const b=schede[i]&&schede[i].querySelector('.apri');b&&b.focus({preventScroll:true});if(ripr&&tap===i){gioca=true;att=0;tasto()}}
function paese(s){const d=PAESI[s.n],p=app[NP],c=p.querySelector('.corpo');p.setAttribute('aria-label',s.n);
 c.innerHTML=`<h2>${s.n}</h2><p class="date">${s.a>3000?'Comunista dal '+s.da+' a oggi':'Comunista dal '+s.da+' al '+s.a}</p><dl>${[['Al comando',d[0]],['Ingresso',d[1]],['Uscita',d[2]],['La storia',d[3]]].map(x=>`<div><dt>${x[0]}</dt><dd>${x[1]}</dd></div>`).join('')}</dl>`;
 if(d[4].length){const w=document.createElement('div');w.className='vedi';w.innerHTML='<p>Per capire il modello</p>';d[4].forEach(i=>{const b=document.createElement('button');b.type='button';b.textContent=schede[i].dataset.t;b.onclick=()=>apri(i);w.append(b)});c.append(w)}c.insertAdjacentHTML('beforeend','<p class="fo">Fonti</p><ul>'+d[5].map(f=>`<li><a href="${f[1]}" target="_blank" rel="noopener">${f[0]}</a></li>`).join('')+'</ul>');apri(NP)}
schede.forEach((s,i)=>{const b=s.querySelector('.apri');if(b)b.onclick=()=>apri(i)});app.forEach(a=>{const b=a.querySelector('.chiudi');if(b)b.onclick=chiudi});addEventListener('keydown',e=>{if(e.key==='Escape')chiudi()});
rng.oninput=()=>{partito=true;ferma();guida=true;segna(+rng.value,1);let i=-1;TAPPE.forEach((t,j)=>{if(t[0]<=anno)i=j});meta=i;if(tap!==i){scheda(i);L=[...TAPPE[i][1]];man=0}};
// trascinamento e tocco
let g0=null;tela.addEventListener('pointerdown',e=>{g0=[e.clientX,e.clientY,lon,lat,0];if(e.pointerType=='mouse')tela.setPointerCapture(e.pointerId)});
tela.addEventListener('pointermove',e=>{if(!g0)return;const x=e.clientX-g0[0],y=e.clientY-g0[1];if(Math.abs(x)+Math.abs(y)>6)g0[4]=1;if(g0[4]){man=1;lon=g0[2]-x*.32/zo;if(e.pointerType=='mouse')lat=Math.max(-70,Math.min(80,g0[3]+y*.32/zo));L=[lon,lat,L[2]]}});
const ray=new T.Raycaster,v2=new T.Vector2;function trova(e,tol){const b=tela.getBoundingClientRect();for(const d of[0,...tol])for(let i=0;i<(d?10:1);i++){const x=e.clientX-b.left+d*Math.cos(i*.628),y=e.clientY-b.top+d*Math.sin(i*.628);ray.setFromCamera(v2.set(x/b.width*2-1,1-y/b.height*2),cam);const h=ray.intersectObjects(colpi)[0];if(h&&h.distance<cam.position.z&&anno>=per[h.object.userData.k].da)return S[per[h.object.userData.k].i]}return null};addEventListener('pointerup',e=>{if(g0&&!g0[4]&&e.target===tela){const s=trova(e,e.pointerType==='mouse'?[6,12]:[8,15,22]);if(s)paese(s)}g0=null});tela.addEventListener('pointermove',e=>{if(!g0&&e.pointerType==='mouse')tela.style.cursor=trova(e,[8])?'pointer':''});tela.addEventListener('pointercancel',()=>g0=null);
tela.addEventListener('webglcontextlost',e=>{e.preventDefault();ren={setPixelRatio(){},setSize(){},render(){}};document.documentElement.classList.add('senza');rigaElenco()});
let W=0,H=0,cx=0,cy=0;
function misura(){W=tela.clientWidth;H=tela.clientHeight;if(!W)return;larga=palco.clientWidth>=640;ren.setPixelRatio(Math.min(2,devicePixelRatio||1));ren.setSize(W,H,false);cam.aspect=W/H;cam.updateProjectionMatrix();if(larga)cam.setViewOffset(W,H,-W*.165,0,W,H);else cam.clearViewOffset()}
new ResizeObserver(misura).observe(tela);misura();
const w=new T.Vector3,filo=Q('#fili line');new IntersectionObserver(v=>{vis.v=v[0].isIntersecting;},{threshold:[0,.31]}).observe(palco);
segna(A0,1);scheda(0);let t0=0,ac=0;
function passo(t){const dt=Math.min(.06,(t-t0)/1000||0);t0=t;if(!vis.v&&!par.has('fermo'))return requestAnimationFrame(passo);
 const tg=TAPPE[meta][0];if(tap!==meta&&!guida){ac+=dt;const pa=Math.min(.17,2.6/Math.max(1,Math.abs(tg-anno)));if(ac>pa){ac=0;if(anno<tg)segna(anno+1);else if(anno>tg)segna(tg);if(anno===tg){scheda(meta);att=0}}}
 else if(gioca){att+=dt;if(att>+schede[meta].dataset.s){if(meta<TAPPE.length-1)vai(meta+1);else ferma()}}
 const e=1-Math.exp(-dt*2.6);let d=((L[0]-lon+540)%360)-180;if(!g0&&!man){lon+=d*e;lat+=(L[1]-lat)*e}zo+=(L[2]*(larga?1:.98)-zo)*e;giro=man||rid?0:Math.sin(t/4200)*2.2;
 G.rotation.set(lat*Math.PI/180,-(lon+giro)*Math.PI/180,0);cam.position.set(0,0,(larga?590:560*Math.max(1,.95*H/W*1.02))/zo);aura.scale.setScalar(1);
 for(const p of paesi){const v=p.v===1?1:0;p.x+=(v-p.x)*(1-Math.exp(-dt*5));p.fl*=Math.exp(-dt*1.7);p.g.scale.setScalar(1+p.x*.007+p.fl*.012*p.x);p.m.color.copy(p.v===.5?EX:GR).lerp(RO,p.x);p.m.emissive.setRGB(.25*p.x+.75*p.fl,.02*p.x+.3*p.fl,.16*p.fl);p.bl.color.setHex(p.x>.5?0x5a0d09:0x14262e)}
 G.updateMatrixWorld();simbolo(t,dt);ren.render(sc,cam);
 // etichette dei Paesi
 const occ=[];const pr=q=>{w.copy(q).applyMatrix4(G.matrixWorld);const f=w.clone().normalize().dot(cam.position.clone().sub(w).normalize());w.project(cam);return[(w.x+1)/2*W,(1-w.y)/2*H,f]};
 const cr=palco.getBoundingClientRect(),sk=schede[tap];let sb=null;if(larga&&sk){const b=sk.getBoundingClientRect();sb=[b.left-cr.left,b.top-cr.top,b.right-cr.left,b.bottom-cr.top]}if(sb)occ.push(sb);if(larga)occ.push([0,0,250,150]);else occ.push([0,0,150,104]);
 for(const x of[...et].sort((a,b)=>Math.abs(anno-a.s.da)-Math.abs(anno-b.s.da))){const s=x.s,viv=s.da<=anno&&anno<s.a,ve=viv&&(anno-s.da<=1||anno>=1992||(meta===2&&tap===2&&s.da<1950)||(tap===9&&s.da>1960)||(tap===8&&s.da>=1969)),ca=!viv&&anno-s.a<=2&&anno>=s.a;let o=0;const q=pr(x.p);if(!nasc&&(ve||ca)&&q[2]>.3){const b=[q[0]-nomeS(s).length*3.6-4,q[1]-9,q[0]+nomeS(s).length*3.6+4,q[1]+9];if(b[0]>2&&b[2]<W-2&&b[1]>2&&!occ.some(c=>b[0]<c[2]&&b[2]>c[0]&&b[1]<c[3]&&b[3]>c[1])){o=1;occ.push(b)}}x.d.style.opacity=o;x.d.classList.toggle('ex',ca);if(o)x.d.style.transform=`translate(${q[0]}px,${q[1]}px) translate(-50%,-50%)`}
 if(pin.visible){pin.children[0].scale.setScalar(1+(t/900%1)*1.7);pin.children[0].material.opacity=1-(t/900%1);const q=pr(pin.position);const on=q[2]>.12;if(larga&&sb&&on&&!nasc){filo.setAttribute('x1',sb[2]);filo.setAttribute('y1',sb[1]+34);filo.setAttribute('x2',q[0]);filo.setAttribute('y2',q[1]);Q('#fili').style.opacity=1}else Q('#fili').style.opacity=0}
 requestAnimationFrame(passo)}
tasto();requestAnimationFrame(passo);
// misure: il palco deve stare tutto nello schermo mentre la pagina scorre
let vh0=0;function schermo(vh,sopra){if(Math.abs(vh-vh0)<130&&vh0&&schermo.w===innerWidth)return;vh0=vh;schermo.w=innerWidth;const d=vh-sopra;if(palco.clientWidth>=640)palco.style.setProperty('--h',Math.max(520,Math.min(660,d-120))+'px');else palco.style.setProperty('--g',Math.max(225,Math.min(372,d-Q('#schede').offsetHeight-10))+'px')}
if(cms){document.documentElement.classList.add('cms');const dico=()=>parent.postMessage({sentinel:'radar-qn',type:'tappe',n:M,y:Math.round(fermo.getBoundingClientRect().top+scrollY)},'*');
 addEventListener('message',e=>{const d=e.data;if(!d||d.sentinel!=='radar-qn')return;if(d.type==='theme')dico();else if(d.type==='scorri'&&d.p>=0){attivo=true;if(d.vh>0)schermo(d.vh,72);scorri(d.p)}});addEventListener('load',dico);new ResizeObserver(dico).observe(fermo);dico()}
else if(!par.has('fermo')){attivo=true;const f=()=>{schermo(innerHeight,0);corsa.style.height=fermo.offsetHeight+(M-1)*Math.max(420,innerHeight*.8)+'px'},s=()=>{const c=corsa.offsetHeight-fermo.offsetHeight;if(c>0)scorri(Math.max(0,Math.min(1,-corsa.getBoundingClientRect().top/c)))};f();addEventListener('resize',f);new ResizeObserver(f).observe(fermo);addEventListener('scroll',s,{passive:true});document.fonts.ready.then(()=>{vh0=0;f();s()})}
if(par.has('tappa')){gioca=false;segna(TAPPE[+par.get('tappa')][0],1);meta=+par.get('tappa');scheda(meta);[lon,lat,zo]=L=[...TAPPE[meta][1]]}
if(par.has('prova'))window.__rosso={segna,conta,paesi,S,trova,pt,G,cam,W:()=>[W,H],anno:()=>anno,barre:rett};
}
