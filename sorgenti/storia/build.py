import re,base64,json
from icone import svg,CSS
import volti2
from volti import med,CSSV
W={2:['batista'],3:['fidel'],5:['che'],7:['kennedy','kruscev'],11:['obama','raul'],12:['fidelv'],14:['maduro'],15:['trump','canel']}
src=open('/home/claude/repo-cuba/attacco/index.html').read()
ff=''.join(re.findall(r'@font-face\{[^}]*\}',src))
sk=__import__('glob').glob('/root/.claude/skills/synced/*/radar-dataviz/assets/')[0]
rc=open(sk+'radar.css').read(); logo=re.search(r'QN_LOGO_PATH = "([^"]+)"',open(sk+'radar.js').read()).group(1)
b=lambda n:'data:image/webp;base64,'+base64.b64encode(open(f'foto/{n}.webp','rb').read()).decode()
# (anno, giorno, lato A=Avana W=Washington P=porto, icona, titolo, testo, foto)
T=[
('1898','15 febbraio','P','maine','Esplode il Maine',"La corazzata americana salta in aria nel porto dell'Avana. Muoiono 266 marinai. Di chi è la colpa? Non si saprà mai con certezza. Washington, però, ha già deciso: ad aprile è guerra alla Spagna, l'antica padrona di Cuba",('maine',"Palombari al lavoro sul relitto del Maine, 1898","U.S. Naval History and Heritage Command")),
('1902','20 maggio','W','chiave','Libera, con riserva',"Cuba diventa indipendente. Sulla carta. L'emendamento Platt concede agli Stati Uniti il diritto di intervenire nell'isola e apre la porta alla base di Guantánamo. Gli americani sono ancora lì",None),
('1952','10 marzo','A','auto','Batista si riprende tutto',"A pochi mesi dalle elezioni l'ex presidente torna al potere con un colpo di Stato. Washington lo riconosce. L'Avana è il cortile di casa: rum, casinò, Cadillac. Chi non può permettersele, guarda",('porto1948',"Il porto dell'Avana visto dal panfilo del presidente Truman, 1948","U.S. Navy, Harry S. Truman Library")),
('1956','2 dicembre','A','granma','Il Granma, 82 uomini su un barchino',"Fidel Castro torna dal Messico su uno yacht da otto cuccette, il Granma. A bordo sono in 82. Più che uno sbarco è un naufragio. La leggenda comincia così, con i piedi nel fango",None),
('1959','1 gennaio','A','carro','Arrivano i barbudos',"Nella notte di Capodanno Batista scappa. Una settimana dopo Fidel entra all'Avana tra due ali di folla. È una rivolta nazionale, il comunismo può attendere",None),
('1960','4 marzo','P','coubre','Esplode La Coubre',"Un mercantile francese carico di munizioni salta in aria nello stesso porto. I morti sono decine, forse cento. Fidel accusa gli americani, che negano. Il giorno dopo, alla commemorazione delle vittime, pronuncia per la prima volta tre parole: <i>Patria o muerte</i>. Sotto il palco Alberto Korda scatta la foto del Che",None),
('1961','17 aprile','W','bombardiere','La Baia dei Porci',"Rotte a gennaio le relazioni diplomatiche, la Cia manda 1.400 esuli a riprendersi l'isola. Prima i bombardieri, poi lo sbarco. In tre giorni è tutto finito. Male. Davide ringrazia, Golia prende nota",None),
('1962','ottobre','A','missile','Missili tra le palme',"Mosca nasconde i missili a San Cristóbal. Un aereo spia li fotografa, Kennedy schiera le navi. Il mondo trattiene il fiato, poi Kruscev se li riprende. Resta l'embargo, deciso a febbraio. Resta ancora oggi",('missili',"Il sito missilistico di San Cristóbal, 23 ottobre 1962","U.S. Navy, National Security Archive")),
('1980','aprile-ottobre','A','barca','La fuga da Mariel',"Chi vuole andarsene, vada. Fidel apre il porto di Mariel e in sei mesi partono in 125mila, stipati su pescherecci e barche da diporto. L'utopia perde inquilini",('mariel',"Profughi cubani in viaggio verso la Florida, 1980","U.S. Coast Guard")),
('1991','dicembre','A','bici',"Finisce l'Urss, finisce la benzina","Cade Mosca, e con lei il petrolio a prezzi di favore. L'economia perde un terzo del suo valore. Il regime lo chiama <i>Período especial</i>. Di speciale c'è un milione di biciclette importate dalla Cina",None),
('1994','agosto-settembre','A','zattera','A remi',"Senza cibo e senza luce, L'Avana protesta sul Malecón. In poche settimane più di 35mila persone prendono il mare su imbarcazioni di fortuna. Assi, bidoni, preghiere. Il secolo breve si chiude in zattera",None),
('2015','20 luglio','W','ambasciata','Il disgelo',"Dopo 54 anni riaprono le ambasciate. A marzo del 2016 Barack Obama passeggia per L'Avana. Da una portaerei il regime sa difendersi. Da un turista, molto meno",('bandiera',"La bandiera che sventolò sull'ambasciata americana all'Avana, 2015","National Museum of American Diplomacy")),
('2016','25 novembre','A','jeep','Fidel muore, la jeep si ferma',"Le ceneri attraversano l'isola su un rimorchio. A Santiago la jeep russa va in panne, i soldati la spingono a mano. Niente statue, per sua volontà. Di metafore, invece, ce n'è d'avanzo",None),
('2021','11 luglio','A','pentola','Patria y vida',"Migliaia di cubani in piazza, mai così tanti dalla rivoluzione. Cantano <i>Patria y vida</i>, il motto di Fidel capovolto. Il regime risponde con le manette. Cinque anni dopo, centinaia di loro sono ancora in cella",None),
('2026','gennaio','W','petroliera','Si chiudono i rubinetti',"Gli americani catturano Maduro a Caracas. Nel blitz muoiono 32 cubani, dice L'Avana, che perde anche il suo petrolio. Trump minaccia dazi a chiunque ne prenda il posto. Restano le code, il buio, le pentole",None),
('2026','28 dicembre','P','f35','Esplodono le bombe',"Trentadue, di precisione, sganciate nella notte sul porto dell'Avana. Nel mirino c'erano droni d'attacco, sostiene la Casa Bianca. Un pretesto, replica il governo cubano, che rompe le relazioni diplomatiche. <i>Patria o muerte</i>, scrive il viceministro degli Esteri. Di nuovo lì, dove tutto era cominciato",None)]
CH={'A':"L'Avana",'W':'Washington','P':"Nel porto dell'Avana"}
def tappa(i,t):
    a,g,l,k,ti,tx,fo=t; f=''
    if fo: f=f'<figure class="{fo[0]}"><img src="{b(fo[0])}" alt="{fo[1].replace(chr(34),"&quot;")}"><figcaption>{fo[1]}. Foto {fo[2]}</figcaption></figure>'
    v=f'<div class="facce f{len(W[i])}">'+''.join(med(k) for k in W[i])+'</div>' if i in W else ''
    boom='<span class="boom"><i></i><i></i><i></i></span>' if l=='P' else ''
    return f'<li class="t t{l}"><div class="corpo"><div class="dis">{boom}{svg(k)}</div><p class="chi">{CH[l]}</p><p class="anno">{a}<small>{g}</small></p><h2>{ti}</h2><p class="tx">{tx}</p>{(v+f) if l=="P" else ""}</div>{("<div class=fronte>"+f+v+"</div>") if l!="P" and (f or v) else ""}</li>'
salti={5:'62 anni dopo, nello stesso porto',15:'66 anni dopo, di nuovo nello stesso porto'}
li=''.join((f'<li class="salto"><span>{salti[i]}</span></li>' if i in salti else '')+tappa(i,t) for i,t in enumerate(T))
css=ff+rc+CSS+CSSV+'''.facce{display:flex;gap:18px;margin-top:16px}.med i,.med b{text-wrap:balance}.med i{display:block;font-style:normal;font-size:12px;line-height:1.3;color:var(--ink-2);margin-top:1px}.med{width:132px;flex:none;text-align:center}.med b{display:block;font-size:13px;line-height:1.25;margin-top:6px}.fronte figure{margin:0}.fronte>.facce:first-child{margin-top:0}.tP .facce{margin-top:18px}.tP .med{width:142px}
:root{--sag:#17191b;--w:#0086a8;--porto:#d92b21}:root[data-theme=dark]{--sag:#eceeef;--w:#5fd0ff;--porto:#ff5a50}
.teste{display:grid;grid-template-columns:1fr 1fr;margin:30px 0 0;font-weight:700;font-size:15px}.teste span{padding:0 34px 10px 0;text-align:right}.teste span+span{padding:0 0 10px 34px;text-align:left;color:var(--w)}
ol{list-style:none;margin:0;padding:0 0 8px;position:relative}
ol::before{content:"";position:absolute;left:50%;top:0;bottom:40px;width:2px;margin-left:-1px;background:var(--rule)}
.t{position:relative}.t::before{content:"";position:absolute;left:50%;top:0;height:100%;width:2px;margin-left:-1px;background:var(--sag);transform:scaleY(0);transform-origin:top;transition:transform 1.1s ease-out}.t.on::before{transform:none}
.tA .corpo{width:50%;padding:22px 34px 26px 0}.tW .corpo{width:50%;margin-left:50%;padding:22px 0 26px 34px}
.tA+.tW,.tW+.tA{margin-top:-70px}
.tA::after,.tW::after{content:"";position:absolute;left:50%;top:104px;width:11px;height:11px;margin:-6px 0 0 -8.5px;border-radius:50%;border:3px solid var(--bg);background:var(--sag)}.tW::after{background:var(--w)}
.dis{position:relative;max-width:290px;margin:0 0 12px}.tA .dis{margin-left:auto}.tA .corpo{text-align:right}.tA figcaption,.tA .tx{text-align:left}
.tA .chi,.tA .anno,.tA h2{text-align:left}
.chi{display:none;margin:0 0 2px;font-size:13px;font-weight:700}.tW .chi{color:var(--w)}.tP .chi{display:block;color:var(--porto)}
.anno{margin:0;font:700 34px/1 var(--serif);color:var(--title);font-variant-numeric:lining-nums}.anno small{font:500 14px/1 var(--sans);color:var(--ink-2);margin-left:9px}.tW .anno{color:var(--w)}
h2{font:700 21px/1.15 var(--serif);margin:7px 0 6px;color:var(--title)}.tx{margin:0;text-wrap:pretty;font-size:15px;line-height:1.5}
figure{margin:14px 0 0}figure img{display:block;width:100%;height:auto;border-radius:2px}figcaption{font-size:12px;line-height:1.4;color:var(--ink-2);margin-top:6px}
.tP{background:var(--bg);z-index:1;border-top:3px solid var(--porto);border-bottom:1px solid var(--rule);margin:26px 0 22px}.tP::before{display:none}
.tP .corpo{padding:26px 0 26px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:34px;align-content:start}
.tP .dis{grid-column:1;grid-row:1/span 5;max-width:none;align-self:center;margin:0;width:100%}.tP .corpo>:not(.dis){grid-column:2}.tP .anno{font-size:52px;color:var(--porto);margin:4px 0 0}.tP h2{font-size:26px}
.tP figure{grid-column:1/-1!important;margin-top:22px}
ol>.tP:first-child{margin-top:0}
.salto{position:relative;z-index:1;text-align:center;margin:14px 0 -14px}.salto span{background:var(--bg);display:inline-block;padding:8px 14px;font-weight:700;font-size:15px;color:var(--porto)}
.boom{position:absolute;inset:0;pointer-events:none}.boom i{position:absolute;left:50%;top:62%;width:120px;height:120px;margin:-60px;border-radius:50%;border:3px solid var(--porto);opacity:0}
.moto .t .ico{opacity:0;transform:translateX(-46px);transition:opacity .7s,transform 1.1s cubic-bezier(.2,.8,.2,1)}.moto .tW .ico{transform:translateX(46px)}.moto .t .corpo>:not(.dis){opacity:0;transform:translateY(12px);transition:opacity .6s .25s,transform .6s .25s}
.moto .t.on .ico,.moto .t.on .corpo>:not(.dis){opacity:1;transform:none}
.moto .on .boom i{animation:boom 1.7s .75s ease-out}.moto .on .boom i+i{animation-delay:.95s}.moto .on .boom i+i+i{animation-delay:1.15s}
.moto .tP.on .ico{animation:scossa .5s .8s linear}
@keyframes boom{0%{transform:scale(.1);opacity:1;background:var(--porto)}45%{background:transparent}100%{transform:scale(2.3);opacity:0}}
@keyframes scossa{20%{transform:translate(-4px,2px) rotate(-1deg)}40%{transform:translate(4px,-2px) rotate(1deg)}60%{transform:translate(-3px,-1px)}80%{transform:translate(2px,1px)}}
.moto .qui .nave{animation:onda 4.5s ease-in-out infinite;transform-origin:100px 100px}@keyframes onda{0%,100%{transform:rotate(-1.4deg) translateY(1px)}50%{transform:rotate(1.4deg) translateY(-1.5px)}}
.moto .on .ruota{animation:gira 1.3s cubic-bezier(.2,.8,.2,1)}@keyframes gira{from{transform:rotate(-540deg)}}
.moto .tP.on .jet{animation:jet 1s cubic-bezier(.1,.7,.2,1)}@keyframes jet{from{transform:translateX(240px)}}
.moto .qui .mestolo{animation:batti .7s ease-in-out infinite;transform-origin:166px 8px}@keyframes batti{50%{transform:rotate(7deg)}}
.tP .f1 .med{width:220px}.tP .f1 .med b{font-size:14px}.link3d{margin:12px 0 0;font-weight:600;font-size:14px}.link3d a{color:var(--porto)}.r-foot a,.r-note a{color:inherit}
@media(min-width:600px){.fronte>.facce:first-child .med{width:190px}.fronte>.facce:first-child .med b{font-size:14px}.tW>.fronte>.facce{justify-content:flex-end}.t:has(>.fronte){display:grid;grid-template-columns:1fr 1fr;align-items:center}.tA>.fronte{padding-left:34px;margin:0}.tW>.fronte{grid-column:1;grid-row:1;padding-right:34px;margin:0}.tA:has(>.fronte) .corpo{width:auto}.tW:has(>.fronte) .corpo{width:auto;margin:0;grid-column:2;grid-row:1}
.t:has(>.fronte)+.t:not(.tP),.tA+.tW:has(>.fronte),.tW+.tA:has(>.fronte){margin-top:0}}
.moto .t>.fronte{opacity:0;transition:opacity .9s .5s}.moto .t.on>.fronte{opacity:1}.moto .med{transform:scale(.6);transition:transform .7s .55s cubic-bezier(.2,1.5,.4,1)}.moto .med+.med{transition-delay:.72s}.moto .on .med{transform:none}
@media(max-width:599px){.t>.fronte{padding:0 0 26px 30px;margin:-10px 0 0}.teste{display:none}ol{margin-top:22px}ol::before,.t::before,.t::after{left:7px!important}.tA .corpo,.tW .corpo{width:auto;margin:0;padding:16px 0 26px 30px;text-align:left}.tA+.tW,.tW+.tA{margin-top:0}.chi{display:block}.tA .dis,.dis{max-width:220px;margin:0 0 12px}.t::after{top:74px!important}
.tP .corpo{display:block;padding:20px 0 22px}.tP .dis{max-width:300px;margin:0 0 14px}.tP .anno{font-size:46px}.salto{margin-bottom:-10px}}
@media(prefers-reduced-motion:reduce){.moto *{animation:none!important;transition:none!important}}
'''
js='''(function(){var r=document.documentElement,q=new URLSearchParams(location.search),mq=matchMedia("(prefers-color-scheme:dark)"),u=/^(light|dark)$/.test(q.get("theme")||"")?q.get("theme"):null,m=null;
function tema(){r.setAttribute("data-theme",u||m||(mq.matches?"dark":"light"))}tema();mq.addEventListener("change",tema);
addEventListener("message",function(e){var d=e.data;if(!d||d.sentinel!=="radar-qn"||d.type!=="theme")return;m=/^(light|dark)$/.test(d.theme)?d.theme:null;tema();if(/^(#[0-9a-f]{3,8}|rgba?\\([\\d.,%\\s]+\\))$/i.test((d.bg||"").trim()))r.style.setProperty("--bg",d.bg.trim())});
var el=document.querySelector(".radar"),T;function alt(){if(parent!==window)parent.postMessage({sentinel:"radar-qn",type:"height",height:Math.ceil(el.getBoundingClientRect().height)},"*")}
new ResizeObserver(function(){clearTimeout(T);T=setTimeout(alt,60)}).observe(el);addEventListener("load",alt);
var tt=document.querySelectorAll("li.t");if(q.has("statica")||matchMedia("(prefers-reduced-motion:reduce)").matches||!window.IntersectionObserver){tt.forEach(function(t){t.classList.add("on")});return}
r.classList.add("moto");var o=new IntersectionObserver(function(v){v.forEach(function(x){x.target.classList.toggle("qui",x.isIntersecting);if(x.intersectionRatio>=.22)x.target.classList.add("on")})},{threshold:[0,.22]});tt.forEach(function(t){o.observe(t)})})()'''
F=[('U.S. Naval History and Heritage Command','https://www.history.navy.mil/browse-by-topic/disasters-and-phenomena/destruction-of-uss-maine.html'),('Council on Foreign Relations','https://www.cfr.org/timeline/us-cuba-relations'),('Jfk Library','https://www.jfklibrary.org/learn/about-jfk/jfk-in-history/the-bay-of-pigs'),('National Security Archive','https://nsarchive2.gwu.edu/nsa/cuba_mis_cri/photos.htm'),('History Today','https://www.historytoday.com/archive/fidel-castro%E2%80%99s-invasion-cuba'),('Prensa Latina','https://www.prensa-latina.cu/2025/03/04/la-coubre-un-capitulo-mas-del-terrorismo-contra-cuba/'),('Human Rights Watch','https://hrw.org/news/2026/07/10/five-years-on-hundreds-of-cuban-protesters-still-behind-bars'),('Ansa','https://www.ansa.it/sito/notizie/mondo/2026/12/28/gli-usa-attaccano-cuba.-diaz-canel-trump-sta-trascinando-il-suo_aced7224-c12b-4de8-b53a-20e8320b941a.html'),('Al Jazeera','https://www.aljazeera.com/news/2026/12/28/us-strikes-cuba-the-caribbean-island-explained-in-maps-and-charts')]
h=f'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tre esplosioni, un solo porto</title><style>{css}</style></head><body><main class="radar"><header><h1 class="r-title"><span>Tre esplosioni, un solo porto</span><span>Cuba e l'America dal 1898 a oggi</span></h1><svg class="r-logo" viewBox="0 0 795 407" role="img" aria-label="QN Quotidiano Nazionale"><path d="{logo}" fill="currentColor"/></svg><p class="r-sub">Una corazzata, un mercantile, trentadue bombe. In mezzo, 128 anni di sbarchi, missili, zattere e strette di mano. In azzurro le mosse di Washington, in rosso ciò che accade nel porto</p></header>
<div class="teste" aria-hidden="true"><span>L'Avana</span><span>Washington</span></div><ol>{li}</ol>
<p class="r-note">Nota: le distanze tra le tappe non sono proporzionali agli anni. Le cause delle esplosioni del Maine e della Coubre non sono mai state accertate in modo definitivo. Il numero delle bombe del 28 dicembre è quello dichiarato da Donald Trump. Disegni e ritratti Radar, non in scala. Foto d'archivio di enti pubblici americani. Aggiornamento alla sera del 28 dicembre 2026</p>
<footer class="r-foot"><span>Fonte: {", ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in F)}</span><span>Elaborazione Radar – QN</span></footer></main><script>{js}</script></body></html>'''
open('Cuba_linea_del_tempo.html','w').write(h);print(len(h)//1024,'KB')
