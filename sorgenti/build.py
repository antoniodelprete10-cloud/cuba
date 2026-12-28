import base64,os,subprocess,json,re
subprocess.run('/home/claude/npmt/node_modules/.bin/esbuild main.js --bundle --minify --format=iife --outfile=dist.js --log-level=warning --alias:three=/home/claude/npmt/node_modules/three',shell=True,check=True)
q=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
R='/home/claude/rif/iran-notte/assets/';css=open('/home/claude/rif/spazio/assets/radar.css').read()+open('stile.css').read()
ff=''.join(f'@font-face{{font-family:"{n}";font-weight:{w};font-display:swap;src:url({q(R+"fonts/"+f,"font/woff2")}) format("woff2")}}' for n,w,f in[('Libre Franklin','400 500','libre-franklin-latin-400-normal.woff2'),('Libre Franklin',600,'libre-franklin-latin-600-normal.woff2'),('Libre Franklin',700,'libre-franklin-latin-700-normal.woff2'),('Newsreader',700,'newsreader-latin-700-normal.woff2')])
A={f:q('a/'+f,'application/json' if f.endswith('json') else 'image/webp') for f in('baia.json','f35.json','dodici.json','mondo.webp','regione.webp','costa.webp','area.webp','suolo.webp','riva.webp','f35_alto.webp','f35_lato.webp',*[f's{i}.webp' for i in range(6) if os.path.exists(f'a/s{i}.webp')],'foto1.webp','foto2b.webp','foto3b.webp','mini2.webp','mini3.webp','foto4.webp','foto5.webp','foto6.webp')}
d3='' 
radar=open('/home/claude/rif/spazio/assets/radar.js').read()
js=open('dist.js').read().replace('</script','<\\/script')
h=f'<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script>if(/[?&]cms/.test(location.search))document.documentElement.classList.add("cms")</script><title>L\'attacco all\'Avana</title><meta name="claude:search" content="Racconto a scorrimento in 3D di Radar QN, con mappa navigabile, sull\'attacco americano all\'Avana del 28 dicembre 2026: dalle versioni sullo spazio aereo tra Florida e Cuba al modello del velivolo con i suoi numeri, fino alla baia dell\'Avana ricostruita edificio per edificio, al complesso Granma, alle foto diffuse da Trump e alle versioni a confronto. Mappa 3D, globo, infografica giornalistica."><style>{ff}{css}</style></head><body>{open("pagina.html").read()}<script>window.__A={json.dumps(A)}</script><script>{open("/home/claude/rif/iran-notte/assets/d3.min.js").read()}</script><script>{radar}</script><script>{js}</script></body></html>'
open('attacco_avana_3d.html','w').write(h);print(len(h)//1024,'KB')

os.makedirs('web/assets',exist_ok=True)
import shutil
for f in A: shutil.copy('a/'+f,'web/assets/'+f)
open('web/index.html','w').write(h.replace(f'<script>window.__A={json.dumps(A)}</script>',''));print('web',os.path.getsize('web/index.html')//1024,'KB +',sum(os.path.getsize('web/assets/'+f) for f in A)//1024,'KB')
