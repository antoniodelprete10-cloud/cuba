# La strada dell'Avana: quindici facciate disegnate, una per opera
import random,math
from foto import *
from dati import D
L=760
LUCE=[(1,1,1)]*3+[(1,.98,.94),(1,.95,.88),(1,.88,.78),(.96,.74,.66),(.62,.52,.72),(.40,.42,.64),(.34,.38,.60),(.34,.38,.60),(.34,.38,.62),(.40,.42,.64),(.56,.50,.66),(.80,.64,.66)]
MURI=['#f0b94d','#4fb3b0','#e8836b','#f3d9a4','#6fb7dc','#ef9fae','#8cc79a','#d98fb5','#5fa9c9','#e9a24f','#e98b8b','#c9a66b','#58b0a4','#e7c069','#7fa8d8']
notte=lambda i:i>=7
def T(c,i):
    r=[int(c[j:j+2],16) for j in(1,3,5)];return '#%02x%02x%02x'%tuple(min(255,int(v*k)) for v,k in zip(r,LUCE[i]))
def mix(a,b,t):
    p=lambda c:[int(c[j:j+2],16) for j in(1,3,5)];return '#%02x%02x%02x'%tuple(int(x+(y-x)*t) for x,y in zip(p(a),p(b)))
def macchia(rn,x,y,r):
    n=9;P=[]
    for k in range(n):
        a=k/n*6.283;q=r*rn.uniform(.55,1.15);P.append((x+q*math.cos(a)*1.25,y+q*math.sin(a)))
    s='M%.0f %.0f'%((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2)
    for k in range(n):
        a,b=P[k],P[(k+1)%n];s+='Q%.0f %.0f %.0f %.0f'%(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)
    return s+'Z'
VETRI=['#e23b2e','#f2b233','#1f7fbf','#2f9e63','#f4f1e6']
def mezzopunto(x,y,r,i):
    s='';n=7;acc=notte(i)
    for k in range(n):
        a,b=math.pi*(1+k/n),math.pi*(1+(k+1)/n);c=VETRI[k%4];c=c if acc else T(mix(c,'#ffffff',.12),i)
        P=lambda q,t:(x+q*math.cos(t),y+q*math.sin(t));u,v,w,z=P(r,a),P(r,b),P(r*.42,b),P(r*.42,a)
        s+=f'<path d="M{u[0]:.1f} {u[1]:.1f}A{r} {r} 0 0 1 {v[0]:.1f} {v[1]:.1f}L{w[0]:.1f} {w[1]:.1f}A{r*.42:.1f} {r*.42:.1f} 0 0 0 {z[0]:.1f} {z[1]:.1f}Z" fill="{c}"/>'
    s+=f'<path d="M{x-r*.42:.1f} {y}A{r*.42:.1f} {r*.42:.1f} 0 0 1 {x+r*.42:.1f} {y}Z" fill="{"#f7e3a0" if acc else T("#f4f1e6",i)}"/>'
    s+=''.join(f'<path d="M{x+r*.42*math.cos(t):.1f} {y+r*.42*math.sin(t):.1f}L{x+r*math.cos(t):.1f} {y+r*math.sin(t):.1f}" stroke="{T("#4a3524",i)}" stroke-width="1.4"/>' for t in[math.pi*(1+k/n) for k in range(n+1)])
    return s+f'<path d="M{x-r} {y}A{r} {r} 0 0 1 {x+r} {y}Z" fill="none" stroke="{T("#fbf6ea",i)}" stroke-width="4"/>'
def ringhiera(x0,x1,y0,y1,c,passo=9):
    s=f'<path d="M{x0} {y0}H{x1}M{x0} {y1}H{x1}" stroke="{c}" stroke-width="3"/><path d="';k=x0+passo/2
    while k<x1:s+=f'M{k:.1f} {y0}V{y1}';k+=passo
    s+=f'" stroke="{c}" stroke-width="1.3"/><path fill="none" stroke="{c}" stroke-width="1.3" d="';k=x0+passo
    while k+passo<x1:
        m=(y0+y1)/2;s+=f'M{k:.1f} {m}c4 -8 11 -8 {passo} 0c-4 8 -11 8 -{passo} 0';k+=passo*2
    return s+'"/>'
def persiana(x,y,w,h,c,i):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{T(c,i)}"/><path d="';k=y+5
    while k<y+h-3:s+=f'M{x+3} {k:.0f}h{w-6}';k+=4.5
    return s+f'" stroke="{T(mix(c,"#000000",.35),i)}" stroke-width="1.4"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{T(mix(c,"#000000",.45),i)}" stroke-width="1"/>'
def colonna(x,y0,y1,i,w=20):
    b,o=T('#fbf4e4',i),T('#cfc3aa',i)
    return f'<rect x="{x-w/2}" y="{y0}" width="{w}" height="{y1-y0}" fill="{b}"/><rect x="{x+w/2-6}" y="{y0}" width="6" height="{y1-y0}" fill="{o}"/><path d="M{x-w/2-5} {y0}h{w+10}v7h-{w+10}zM{x-w/2-2} {y0+7}h{w+4}v5h-{w+4}zM{x-w/2-5} {y1-12}h{w+10}v12h-{w+10}z" fill="{b}"/><path d="M{x-w/2-5} {y0+7}h{w+10}M{x-w/2-5} {y1-12}h{w+10}" stroke="{o}" stroke-width="1.5"/>'
def palma(x,b,h,i,sc=1,v=0):
    rn=random.Random(int(x*7+h));t=b-h;c=T('#a99c8c',i);s=f'<path d="M{x-7*sc} {b}Q{x-10*sc} {b-h*.4} {x-4*sc+v} {t}h{8*sc}Q{x+9*sc} {b-h*.4} {x+8*sc} {b}Z" fill="{c}"/><path d="M{x+2*sc} {b}Q{x+3*sc} {b-h*.4} {x+1*sc+v} {t}h{3*sc}Q{x+9*sc} {b-h*.4} {x+8*sc} {b}Z" fill="{T("#7d7164",i)}"/><rect x="{x-5*sc+v}" y="{t-4}" width="{10*sc}" height="{32*sc}" rx="4" fill="{T("#6f9a4a",i)}"/><g class="ch" style="transform-origin:{x+v}px {t}px">'
    for a in(-2.95,-2.55,-2.1,-1.7,-1.35,-.95,-.5,-.15,-3.3,.25):
        l=rn.uniform(62,78)*sc;ex,ey=x+v+l*math.cos(a),t+l*math.sin(a)*.75+l*.32;mx,my=x+v+l*.55*math.cos(a),t+l*.95*math.sin(a)-6*sc
        d=''
        for k in range(3,15):
            u=k/14;px=(1-u)**2*(x+v)+2*u*(1-u)*mx+u*u*ex;py=(1-u)**2*t+2*u*(1-u)*my+u*u*ey;q=17*sc*(1-abs(u-.5)*1.1);sg=1 if math.cos(a)>0 else -1
            d+=f'M{px:.1f} {py:.1f}l{sg*q*.45:.1f} {q:.1f}M{px:.1f} {py:.1f}l{sg*q*.75:.1f} {-q*.25:.1f}'
        g=T(rn.choice(['#3f7d3a','#4f9345','#2f6a35']),i);s+=f'<path d="M{x+v} {t}Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}{d}" fill="none" stroke="{g}" stroke-width="{2.4*sc:.1f}" stroke-linecap="round"/>'
    return s+'</g>'
def lampione(x,b,i):
    c=T('#26332f',i) if not notte(i) else '#141a22';h=150;a=notte(i)
    s=f'<circle cx="{x}" cy="{b-h-13}" r="80" fill="url(#lume)"/>' if a else ''
    return s+f'<path d="M{x-8} {b}h16l-4 -14h-8zM{x-3} {b-14}h6l-1.5 -{h-22}h-3z" fill="{c}"/><path d="M{x-9} {b-h-24}h18l-4 24h-10z" fill="{"#ffe9ae" if a else T("#eef3f1",i)}" stroke="{c}" stroke-width="2"/><path d="M{x-12} {b-h-24}h24l-12 -11z" fill="{c}"/>'
def panni(x0,x1,y,i):
    rn=random.Random(i);s=f'<path d="M{x0} {y}Q{(x0+x1)/2} {y+16} {x1} {y}" fill="none" stroke="{T("#6b625a",i)}" stroke-width="1.2"/>';n=5
    for k in range(n):
        u=(k+.6)/n;px=x0+(x1-x0)*u;py=y+32*u*(1-u);c=T(rn.choice(['#ffffff','#e4574b','#f2c14e','#3f8fc4','#f3e9da','#58b0a4']),i)
        d=[f'M{px-9} {py}h18l-2 25h-14z',f'M{px-7} {py}l-6 5l4 6l3 -2v18h13v-18l3 2l4 -6l-6 -5q-7 5 -15 0z',f'M{px-7} {py}h14l2 28h-6l-3 -17l-3 17h-6z'][rn.randrange(3)]
        s+=f'<path class="pa" style="transform-origin:{px:.0f}px {py:.0f}px;animation-delay:-{k*.7}s" d="{d}" fill="{c}"/>'
    return s
def lampadine(x,y,w,h,passo=13):
    P=[];k=0;t=2*(w+h);n=int(t/passo)
    for j in range(n):
        d=j*t/n
        P.append((x+d,y) if d<w else (x+w,y+d-w) if d<w+h else (x+w-(d-w-h),y+h) if d<2*w+h else (x,y+h-(d-2*w-h)))
    return ''.join(f'<g class="lp{q}" fill="#ffe39a">'+''.join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.6"/>' for a,b in P[q::2])+'</g>' for q in(0,1))
def esc(s):return s.replace("'",'&#39;')
# ---- oggetti disegnati al posto degli autori senza foto (centro x=170, base y=468)
OG={
'a4':'<g fill="none" stroke="#3b3f44" stroke-width="6" stroke-linecap="round"><path d="M170 352L128 466M170 352L214 466M170 352V462"/></g><path d="M150 340h40v16h-40z" fill="#23272b"/><path d="M122 268h82a6 6 0 0 1 6 6v62a6 6 0 0 1-6 6h-82a6 6 0 0 1-6-6v-62a6 6 0 0 1 6-6z" fill="#5b636b"/><path d="M116 300h94v36a6 6 0 0 1-6 6h-82a6 6 0 0 1-6-6z" fill="#474e55"/><circle cx="142" cy="244" r="26" fill="#30353a" stroke="#828b93" stroke-width="3"/><circle cx="190" cy="248" r="21" fill="#30353a" stroke="#828b93" stroke-width="3"/><g fill="#828b93"><circle cx="142" cy="244" r="6"/><circle cx="190" cy="248" r="5"/><circle cx="142" cy="229" r="4"/><circle cx="129" cy="251" r="4"/><circle cx="155" cy="251" r="4"/></g><path d="M116 290H94l-10-10v52l10-10h22z" fill="#23272b"/><path d="M84 280v52" stroke="#7fd3ee" stroke-width="5"/><path d="M210 300h16v12h-16z" fill="#23272b"/><path d="M130 280h40" stroke="#aab3ba" stroke-width="3"/>',
'a5':'<path d="M118 398h104v9H118zM124 407h9v61h-9zM207 407h9v61h-9zM128 440h84v6h-84z" fill="#8a5a33"/><path d="M118 398h104" stroke="#c08a52" stroke-width="3"/><g transform="rotate(14 170 390)"><path d="M163 238h14v104h-14z" fill="#3a2214"/><path d="M159 214h22l-3 26h-16z" fill="#2a180d"/><path d="M170 318c22 0 30 12 26 26c-3 11 12 18 12 38c0 22-17 33-38 33s-38-11-38-33c0-20 15-27 12-38c-4-14 4-26 26-26z" fill="#c9793a" stroke="#6d3a17" stroke-width="4"/><circle cx="170" cy="357" r="13" fill="#23120a" stroke="#f0c98d" stroke-width="2.5"/><path d="M155 392h30v6h-30z" fill="#3a2214"/><path d="M166 222V392M170 222V392M174 222V392" stroke="#f4e6c8" stroke-width=".9"/><path d="M163 256h14M163 270h14M163 284h14M163 298h14" stroke="#d9c08d" stroke-width="1.2"/></g>',
'b1':'<path d="M96 244l74 224l74-224z" fill="#ffe9ae" opacity=".20"/><ellipse cx="170" cy="462" rx="42" ry="7" fill="#23272b"/><path d="M167 300h6v160h-6z" fill="#c3cad0"/><rect x="146" y="238" width="48" height="66" rx="22" fill="#d5dbe0" stroke="#7c858d" stroke-width="3"/><path d="M146 262h48M146 280h48M158 242v58M170 238v66M182 242v58" stroke="#59626a" stroke-width="3"/><path d="M146 268h48v7h-48z" fill="#ff5a50"/>',
'b2':'<g stroke="#6f4a2b" stroke-width="7" stroke-linecap="round"><path d="M170 344L126 466M170 344L216 466M170 344V462"/></g><circle cx="170" cy="342" r="10" fill="#c79a4b"/><g transform="rotate(-24 170 326)"><path d="M98 312h96v30H98z" fill="#c79a4b"/><path d="M98 312h96v9H98z" fill="#e6c27c"/><path d="M194 316h34v22h-34z" fill="#a87c35"/><path d="M84 306h16v42H84z" fill="#8a6428"/><path d="M228 319h12v16h-12z" fill="#23272b"/><path d="M84 306v42" stroke="#bfe6f5" stroke-width="4"/></g>',
'b3':'<path d="M100 404h140v9H100zM110 413h9v55h-9zM221 413h9v55h-9z" fill="#6f4a2b"/><path d="M136 262h68v84h-68z" fill="#f6f3ea"/><path d="M146 276h46M146 287h40M146 298h46M146 309h28" stroke="#8b8d90" stroke-width="2.5"/><path d="M108 336h124v13H108z" fill="#1f2428"/><circle cx="106" cy="342" r="9" fill="#4a5157"/><circle cx="234" cy="342" r="9" fill="#4a5157"/><path d="M122 349h96l18 55H104z" fill="#39434b"/><path d="M122 349h96l4 12H118z" fill="#56626b"/><g fill="#e9ecee"><circle cx="126" cy="374" r="4.4"/><circle cx="141" cy="374" r="4.4"/><circle cx="156" cy="374" r="4.4"/><circle cx="171" cy="374" r="4.4"/><circle cx="186" cy="374" r="4.4"/><circle cx="201" cy="374" r="4.4"/><circle cx="214" cy="374" r="4.4"/><circle cx="121" cy="388" r="4.4"/><circle cx="137" cy="388" r="4.4"/><circle cx="153" cy="388" r="4.4"/><circle cx="169" cy="388" r="4.4"/><circle cx="185" cy="388" r="4.4"/><circle cx="202" cy="388" r="4.4"/><circle cx="218" cy="388" r="4.4"/></g>',
'b4':'<path d="M104 408h132v9H104zM165 417h10v43h-10zM140 460h60v8h-60z" fill="#d9dee2"/><path d="M122 330h96l-14 52q-34 14-68 0z" fill="#dff1f7" opacity=".9"/><path d="M163 386h14v14h-14zM144 400h52v8h-52z" fill="#dff1f7"/><circle cx="147" cy="308" r="31" fill="#ef7f93"/><circle cx="194" cy="308" r="31" fill="#6d4028"/><circle cx="136" cy="298" r="8" fill="#f8b4c0"/><circle cx="184" cy="298" r="8" fill="#94613f"/><path d="M196 282l26-52" stroke="#e8edf0" stroke-width="5" stroke-linecap="round"/><path d="M122 330h96" stroke="#ffffff" stroke-width="4"/><g fill="#c43a50"><circle cx="150" cy="316" r="2.4"/><circle cx="140" cy="318" r="2.4"/><circle cx="160" cy="306" r="2.4"/></g>',
'b5':'<path d="M92 402h156v10H92zM102 412h9v56h-9zM229 412h9v56h-9z" fill="#7a5130"/><path d="M130 402v-74q0-10 8-16v-34h18v34q8 6 8 16v74z" fill="#7a4a1c" opacity=".95"/><path d="M130 352h34v32h-34z" fill="#f1e6cc"/><path d="M136 362h22M136 372h16" stroke="#b03228" stroke-width="3"/><path d="M137 270h20v12h-20z" fill="#1d2023"/><path d="M178 372h26l-3 30h-20z" fill="#dff1f7" opacity=".55"/><path d="M180 386h22l-1.600 16h-18.500z" fill="#c07a2c"/><g fill="#f6f3ea" stroke="#33383c" stroke-width="1.5"><path d="M208 390h34v12h-34z"/><path d="M100 390h24v12h-24z"/></g><path d="M225 390v12" stroke="#33383c"/><g fill="#23272b"><circle cx="214" cy="396" r="1.800"/><circle cx="219" cy="396" r="1.800"/><circle cx="234" cy="396" r="1.800"/><circle cx="107" cy="396" r="1.800"/><circle cx="117" cy="396" r="1.800"/></g>'}
# altezza, posizione orizzontale (sinistra), base
AU={'a1':(182,86,420),'a2':(240,86,477),'a3':(176,112,415),'a6':(178,84,413),'a6-2':(186,116,428),'a6-3':(176,74,413),'a7':(178,93,413),'b6':(226,103,470),'b7':(184,None,424),'b8':(166,48,413),'b8-2':(150,94,420)}
def modulo(i):
    k,tipo,tit,aut=D[i][:4];rn=random.Random(i*31+5);n=notte(i);y0=[58,34,72,20,50,64,28,44,24,60,30,70,48,36,56][i];m=MURI[i];o='';BI,OM=T('#fbf4e4',i),T('#cfc3aa',i);deg=.35+(i/14)
    # vuoto tra le case: lampione, palma, panni
    o+=palma(372,470,300+rn.randrange(50),i,1.15,rn.choice([-14,12]))+(panni(306,454,150+rn.randrange(40),i) if i%2==0 else '')+lampione(428,474,i)
    # corpo
    o+=f'<rect x="-310" y="{y0}" width="620" height="{470-y0}" fill="{T(m,i)}"/><rect x="-310" y="{y0}" width="620" height="{470-y0}" fill="url(#int)"/>'
    for q in range(int(4+deg*6)):
        x,y,r=rn.uniform(-290,290),rn.uniform(y0+30,450),rn.uniform(8,22+deg*12);o+=f'<path d="{macchia(rn,x,y,r)}" fill="{T(mix(m,"#cdb99a",.62),i)}"/>'
        if q%2==0 and i>4:
            o+=f'<path d="{macchia(rn,x,y,r*.6)}" fill="{T("#b5674a",i)}"/><path d="M{x-r*.5:.0f} {y-3:.0f}h{r:.0f}M{x-r*.4:.0f} {y+4:.0f}h{r*.8:.0f}M{x:.0f} {y-3:.0f}v7" stroke="{T("#d9a184",i)}" stroke-width="1"/>'
    o+=''.join(f'<path d="M{x} {y0+22}q{rn.uniform(-3,3):.0f} 40 0 {rn.uniform(40,95):.0f}h{rn.uniform(5,12):.0f}q3 -40 0 -{rn.uniform(60,95):.0f}z" fill="#3a2a20" opacity=".10"/>' for x in(rn.uniform(-295,280) for _ in range(6)))
    if tipo=='film':  # cinema déco
        c=T(mix(m,'#ffffff',.45),i);o+=f'<path d="M-310 {y0+14}h620v10h-620zM-310 {y0+32}h620v5h-620zM-310 {y0+44}h620v5h-620z" fill="{c}"/><path d="M-316 {y0}h632v14h-632z" fill="{BI}"/>'
        for x in(-200,-130,-60,10,80,150,220):
            o+=f'<rect x="{x-20}" y="{y0+64}" width="40" height="{140-y0-64}" rx="6" fill="{"#ffd98a" if n and x in(-130,80) else T("#2f4650",i)}" stroke="{BI}" stroke-width="4"/><path d="M{x-20} {(y0+204)/2:.0f}h40M{x} {y0+64}V140" stroke="{BI}" stroke-width="2.5"/>'
        o+=f'<path d="M-300 6h42v{160}h-42z" fill="{T("#b7281f",i) if not n else "#7d1a17"}" stroke="{BI}" stroke-width="4"/>'+''.join(f'<text class="neon" x="-279" y="{42+34*q}" text-anchor="middle" font-size="31" font-weight="700" fill="#ffe9ae">{l}</text>' for q,l in enumerate('CINE'))
        o+=f'<path d="M-258 158h530l12 52h-554z" fill="#fff6dd"/><path d="M-270 210h554v8h-554z" fill="#b7281f"/>'+('<path d="M-262 218h538l50 130h-638z" fill="#ffe9ae" opacity=".13"/>' if n else '')+f'<path d="M-258 158h530" stroke="#b7281f" stroke-width="6"/><g>{lampadine(-262,164,538,41,15)}</g>'
        o+=f'<text x="7" y="196" text-anchor="middle" font-size="{31 if len(tit)<24 else 29}" class="ti" fill="#17191b">{esc(tit)}</text>'
    else:             # casa coloniale con balconi e vetrate
        o+=f'<path d="M-318 {y0+8}h636v7h-636zM-312 {y0+15}h624v7h-624z" fill="{BI}"/><path d="M-312 {y0+22}h624" stroke="{OM}" stroke-width="2.5"/><path d="M-314 {y0-20}h628v5h-628z" fill="{BI}"/><path d="{"".join(f"M{x} {y0-15}q5 11 0 23h9q-5 -12 0 -23z" for x in range(-306,300,18))}" fill="{BI}"/>'
        p=['#2f7f86','#3f6f4c','#1f6fa8','#8a4a36','#41705f'][i%5]
        for q,x in enumerate((-215,-75,75,215)):
            lu=n and (q+i)%3==0;a=y0+50;o+=f'<rect x="{x-24}" y="{a}" width="48" height="{146-a}" fill="{"#ffd98a" if lu else T("#1d2b30",i)}"/>'+mezzopunto(x,a,24,i)+persiana(x-46,a,22,146-a,p,i)+persiana(x+24,a,22,146-a,p,i)
            o+=ringhiera(x-54,x+54,124,146,T('#1e2623',i))+f'<path d="M{x-58} 146h116v6h-116z" fill="{BI}"/>'
            if (q+i)%2:o+=''.join(f'<circle cx="{x-44+z*9}" cy="{121-(z*7%5)}" r="6.5" fill="{T(["#d6336c","#4f9345","#e8590c","#3f7d3a"][z%4],i)}"/>' for z in range(4))
        c='#1d3b42' if tipo=='libro' else '#5a1f2a';c=T(c,i) if not n else mix(c,'#000000',.25)
        o+=f'<path d="M-262 160h534v46h-534z" fill="{c}" stroke="{BI}" stroke-width="3"/><path d="M-256 166h522v34h-522z" fill="none" stroke="#e5c57c" stroke-width="1.200"/>'
        o+=f'<text x="5" y="193" text-anchor="middle" font-size="{30 if len(tit)<24 else 28}" class="ti{" neon" if tipo=="disco" else ""}" fill="{"#fff2cf" if tipo=="libro" else "#ffd6a0"}">{esc(tit)}</text>'
    o+=colonna(-290,210,470,i)+colonna(290,210,470,i)
    if tipo!='film':o+=f'<path d="M-304 206h608v8h-608z" fill="{BI}"/>'
    # porta: dentro è buio, l'autore si affaccia dalla mezza porta
    o+=f'<path d="M78 470V296a92 78 0 0 1 184 0V470z" fill="{BI}"/><g clip-path="url(#porta)"><rect x="85" y="215" width="170" height="256" fill="{"#050404" if k=="b6" else "#15100d"}"/><ellipse cx="170" cy="{330}" rx="120" ry="120" fill="url(#lume)" opacity="{0 if k=="b6" else .55}"/>'
    foto=[q for q in(k,k+'-2',k+'-3') if q in AU]
    if foto:
        for z,q in enumerate(foto):
            h,x,b=AU[q];d,w=autore(q,h);x=x if x is not None else 256-w;cap=['autore','autore','autore'][0]
            o+=f'<image class="au n{len(foto)} t{z}" href="{d}" x="{x:.0f}" y="{b-h}" width="{w:.1f}" height="{h}"/>'
    else:o+=OG[k]
    o+='</g>'
    if foto and k!='b6':
        p=T('#2f7f86',i) if tipo!='film' else T('#8d2620',i);s=mix(p,'#000000',.35);o+=f'<path d="M85 408h170v62H85z" fill="{p}"/><path d="M85 404h170v7H85z" fill="{BI}"/><path d="M94 420h70v40H94zM176 420h70v40h-70z" fill="none" stroke="{s}" stroke-width="3"/><path d="M170 411v59" stroke="{s}" stroke-width="2"/>'
    o+=f'<path d="M85 470V296a85 72 0 0 1 170 0V470" fill="none" stroke="{OM}" stroke-width="2"/><path d="M162 216h16l-3 18h-10z" fill="{BI}" stroke="{OM}"/>'
    # l'opera
    if tipo=='libro':
        d=opera(k,150,106);cp,cw,cs=copertina(k,212)
        o+=f'<path d="M-268 214h330v256h-330z" fill="{T("#33231a",i)}"/><path d="M-268 214h330" stroke="{BI}" stroke-width="5"/>'
        x=-264
        while x<54:
            w=rn.choice([7,9,11,13]);h=rn.uniform(24,34);c=rn.choice(['#a63a2c','#d8a23c','#2c6f7a','#e8dcc0','#4e6b3b','#6d3a52','#30506e']);o+=f'<rect x="{x}" y="{466-h:.0f}" width="{w}" height="{h:.0f}" fill="{T(mix(c,"#33231a",.12),i)}"/><path d="M{x+2} {472-h:.0f}h{w-4}" stroke="#f3e3b4" stroke-width="1.200" opacity=".7"/>';x+=w+1
        o+=f'<g transform="rotate(4 -20 300)"><rect x="-88" y="246" width="142" height="106" fill="#000" opacity=".4"/><rect x="-92" y="241" width="142" height="106" fill="#fdfaf1"/><image href="{d}" x="-86" y="247" width="130" height="94" preserveAspectRatio="xMidYMid slice"/><circle cx="-21" cy="243" r="4.5" fill="#d1452f"/></g>'
        x0=-248;o+=f'<g class="cop"><path d="M{x0+cw} 226l11 -5v211l-11 6z" fill="#efe6d2"/><path d="M{x0+cw+3.5:.1f} 225v210M{x0+cw+7:.1f} 223v211" stroke="#c9bda1" stroke-width="1"/><path d="M{x0} 226l11 -5h{cw:.1f}l-11 5z" fill="#fffaf0"/><rect x="{x0}" y="226" width="{cw:.1f}" height="212" fill="{cs}"/><image href="{cp}" x="{x0}" y="226" width="{cw:.1f}" height="212" preserveAspectRatio="none"/><path d="M{x0+5} 226v212" stroke="#000" opacity=".22" stroke-width="1.5"/><path d="M{x0} 226h3v212h-3z" fill="#fff" opacity=".18"/></g>'
    elif tipo=='film':
        d=opera(k,300,200);o+=f'<rect x="-262" y="226" width="318" height="220" rx="4" fill="#1b1513"/><rect x="-262" y="226" width="318" height="220" rx="4" fill="none" stroke="{BI}" stroke-width="3"/>{lampadine(-257,231,308,210,16)}<image class="telo" href="{d}" x="-247" y="241" width="288" height="190" preserveAspectRatio="xMidYMid slice"/><path class="fascio" d="M-247 241h288v190h-288z" fill="#fff"/>'
    else:
        d=None if k=='a3' else copertina(k,198)[0] if k in('a6','b8') else opera(k,200,200);c='#00a9d4' if i<7 else '#d1452f'
        o+=f'<path d="M-268 214h330v256h-330z" fill="{T("#2b1c1a",i)}"/><path d="M-268 214h330" stroke="{BI}" stroke-width="5"/><path d="M-268 440h330v7h-330z" fill="{T("#8a5a33",i)}"/><path d="M-264 447h322v23h-322z" fill="{T("#4a2f22",i)}"/>'
        o+=f'<g class="gira" style="transform-origin:-164px 337px"><circle cx="-164" cy="337" r="97" fill="#101112"/><g fill="none" stroke="#3a3d40">'+''.join(f'<circle cx="-164" cy="337" r="{r}" stroke-width="{1.6 if r%12==0 else .7}"/>' for r in range(40,95,4))+f'</g><path d="M-164 337L-250 300A94 94 0 0 1 -232 272ZM-164 337L-78 374A94 94 0 0 1 -96 402Z" fill="#fff" opacity=".10"/><circle cx="-164" cy="337" r="33" fill="{c}"/><path d="M-188 337a24 24 0 0 1 48 0" fill="none" stroke="#fff" stroke-width="1.500"/><circle cx="-164" cy="358" r="3" fill="#fff"/><circle cx="-164" cy="337" r="4" fill="#101112"/></g>'
        if d:o+=f'<rect x="-154" y="233" width="207" height="207" fill="#0b0b0c" opacity=".45"/><rect x="-158" y="229" width="208" height="208" fill="#f6f1e4"/><image href="{d}" x="-153" y="234" width="198" height="198"/>'
        o+=f'<g fill="{c}" class="note"><path d="M-240 262v-26l17 -5v25a6 5 0 1 1 -3 -4v-14l-11 3v21a6 5 0 1 1 -3 -4z"/><path d="M-216 252v-22l3 -1q2 7 9 9v4q-5 0 -9 -3v17a6 5 0 1 1 -3 -4z"/></g>'
        if k=='a3':
            q=Image.open('img/a3-o.png').convert('RGB');o+=f'<rect x="-62" y="236" width="112" height="205" fill="#000" opacity=".45"/><rect x="-66" y="231" width="112" height="206" fill="#f8f6ef"/><image href="{b64(q,90)}" x="-63" y="234" width="106" height="200" preserveAspectRatio="none"/>'
    # marciapiede davanti alla casa
    return f'<g transform="translate({i*L})" class="mo" data-i="{i}">{o}</g>'
def suolo():
    s=''
    for i in range(-1,16):
        j=min(14,max(0,i));x=i*L-L/2;s+=f'<rect x="{x}" y="470" width="{L+1}" height="24" fill="{T("#d8cbb2",j)}"/><rect x="{x}" y="490" width="{L+1}" height="7" fill="{T("#a39780",j)}"/><rect x="{x}" y="497" width="{L+1}" height="63" fill="{T("#6f6a66",j)}"/><path d="'+''.join(f'M{x+k} 470l-8 20' for k in range(0,L,48))+f'" stroke="{T("#b7aa90",j)}" stroke-width="1.500"/><path d="'+''.join(f'M{x+k} 531h46' for k in range(10,L,95))+f'" stroke="{T("#d9d2c0",j)}" stroke-width="3" opacity=".7"/>'
        if i>=0 and notte(j) and i<15:s+=f'<ellipse cx="{i*L+428}" cy="492" rx="95" ry="17" fill="#ffd98a" opacity=".22"/><ellipse cx="{i*L+20}" cy="494" rx="230" ry="16" fill="#ffd98a" opacity=".12"/>'
    return s
def lontano():
    w=5200;s=f'<rect x="-400" y="392" width="{w+800}" height="90" fill="var(--mare)"/><path d="'+''.join(f'M{x} {400+(x*7)%60}h{18+(x%5)*6}' for x in range(-300,w,34))+'" stroke="#fff" opacity=".28" stroke-width="1.500"/><g fill="var(--sag)">'
    for a in range(0,w,900):
        s+=f'<path d="M{a} 395l24 -30h28v-6h14v6h70l20 12h60l26 18z"/><path d="M{a+54} 360l4 -56h12l4 56zM{a+56} 304v-10h16v10z"/><path d="M{a+420} 395v-46h40v-14h26v-22q24 -40 48 0v22h26v14h40v46zM{a+507} 292h6v-22h-6z"/>'
        for x,h in((640,60),(680,92),(716,48),(760,74),(800,40)):s+=f'<rect x="{a+x}" y="{395-h}" width="34" height="{h}"/>'
    return s+f'</g><path d="M-400 438h{w+800}v34H-400z" fill="var(--muro)"/><path d="M-400 438h{w+800}" stroke="#fff" opacity=".35" stroke-width="3"/>'
def auto():
    r=lambda x:f'<g transform="translate({x} 60)"><circle r="17" fill="#15181a"/><circle r="12.500" fill="#f5f3ec"/><circle r="9" fill="#2a2f33"/><g class="ruota"><circle r="7" fill="#cfd6da"/><path d="M-7 0H7M0 -7V7" stroke="#7d878d" stroke-width="1.500"/></g></g>'
    return f'''<ellipse cx="118" cy="77" rx="118" ry="6" fill="#000" opacity=".28"/><path class="fari" d="M228 44l230 -26v72z" fill="url(#faro)"/>
<path d="M4 33q2 -13 14 -14q30 0 58 5l16 -20q3 -4 9 -4h40q7 0 12 5l20 21q34 1 52 10q7 4 6 14l-1 9q-1 4 -6 4H12q-7 0 -8 -6z" fill="#0b9cc4"/>
<path d="M4 33q2 -13 14 -14q30 0 58 5l-4 8q-30 3 -66 11z" fill="#f4f1e8"/><path d="M6 45q50 -9 100 -8q70 0 124 6l1 5q-60 -5 -125 -4q-50 0 -100 8z" fill="#f4f1e8"/>
<path d="M82 24l13 -17q2 -3 7 -3h15v20zM122 4h18q5 0 9 4l15 16h-42z" fill="#17313a"/><path d="M80 24h88" stroke="#e6ebee" stroke-width="2"/><path d="M96 9l-10 13M128 7l-6 14" stroke="#7fd3ee" stroke-width="2" opacity=".6"/>
<path d="M118 25v36M80 26q-6 18 0 36" stroke="#08718f" stroke-width="1.300" fill="none"/><path d="M106 33h9M157 33h9" stroke="#e6ebee" stroke-width="2.500"/>
<path d="M-1 58h26v6h-22q-5 0 -4 -6zM205 57h30q3 7 -4 8h-26z" fill="#dfe5e8" stroke="#8d979d" stroke-width="1"/><circle cx="226" cy="42" r="6.500" fill="#fff7d8" stroke="#aeb8be" stroke-width="2"/><path d="M5 34l7 -9l2 12z" fill="#e23b2e"/>
<path d="M132 -4q-4 -12 6 -12q9 1 6 12z" fill="#1c1512"/><path d="M31 62a21 21 0 0 1 42 0zM163 62a21 21 0 0 1 42 0z" fill="#0c1417"/>{r(52)}{r(184)}'''.replace('<path d="M132 -4q-4 -12 6 -12q9 1 6 12z" fill="#1c1512"/>','')
DEFS='''<defs><linearGradient id="int" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#3a2210" stop-opacity=".22"/></linearGradient><radialGradient id="lume"><stop offset="0" stop-color="#ffd98a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb85a" stop-opacity="0"/></radialGradient><linearGradient id="faro"><stop offset="0" stop-color="#fff3c4" stop-opacity=".75"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></linearGradient><linearGradient id="piega"><stop offset="0" stop-color="#000" stop-opacity=".05"/><stop offset=".42" stop-color="#000" stop-opacity="0"/><stop offset=".495" stop-color="#2a1608" stop-opacity=".55"/><stop offset=".505" stop-color="#2a1608" stop-opacity=".5"/><stop offset=".57" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".06"/></linearGradient><clipPath id="porta"><path d="M85 470V296a85 72 0 0 1 170 0V470z"/></clipPath><clipPath id="libro"><path d="M-245 233q71 -11 139 5v179q-68 -16 -139 -5zM-100 238q68 -16 139 -5v179q-71 -11 -139 5z"/></clipPath></defs>'''
