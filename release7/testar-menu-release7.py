"""Varredura do menu do release 7: redimensiona um iframe de 320 a 1600 px (passo 10) nas alturas dadas e, em cada largura,
confere coluna × botão "Nesta página", abre o painel com clique, mede altura/posição, sobreposições, fechar fora e no resize.
Uso: python3 release7/testar-menu-release7.py release7/previa-estagiario-release7-A.html 900,480 /pasta-temporaria/saida.json
(cria _in.html/_out.html na pasta da saída)."""
import sys, subprocess, re, html, json, pathlib, shutil
prev, alturas, saida = sys.argv[1], [int(x) for x in sys.argv[2].split(',')], pathlib.Path(sys.argv[3])
d = saida.parent
shutil.copy(prev, d / '_in.html')
larg = list(range(320, 1601, 10))
outer = '''<!doctype html><body style="margin:0"><iframe id="f" src="_in.html" style="border:0;display:block"></iframe><script>
var L=%s,H=%s,res=[],f=document.getElementById('f');
function esp(ms){return new Promise(function(r){setTimeout(r,ms)})}
function fixo(e,w){for(var q=e;q&&q.nodeType===1;q=q.parentElement){if(w.getComputedStyle(q).position==='fixed')return q}return null}
async function run(){await esp(1500);
 for(var hi=0;hi<H.length;hi++){var h=H[hi];
  for(var i=0;i<L.length;i++){var w=L[i];f.style.width=w+'px';f.style.height=h+'px';await esp(120);
   var W=f.contentWindow,D=f.contentDocument;W.scrollTo(0,6000);W.dispatchEvent(new Event('scroll'));await esp(80);
   var r={w:w,h:h};var det=D.getElementById('tjpr-estagio-menu-m');
   var col=D.querySelector('.snav.r7n:not(.r7n-m)');var cr=col&&col.getBoundingClientRect();r.col=!!(cr&&cr.height>50&&W.getComputedStyle(col).visibility==='visible');
   var tops=[].filter.call(D.querySelectorAll('#tjpr-estagio-conteudo .top'),function(t){var c=W.getComputedStyle(t),b=t.getBoundingClientRect();return c.display!=='none'&&c.visibility!=='hidden'&&b.width>0&&b.bottom>0&&b.top<h});r.top=tops.length;
   if(det&&det.getClientRects().length){var sm=det.querySelector('summary'),b=sm.getBoundingClientRect();r.pill=true;
    // sobreposições no botão: qualquer elemento fixo fora do details nos pontos do botão
    var pts=[[b.left+4,b.top+4],[b.right-4,b.top+4],[b.left+b.width/2,b.top+b.height/2],[b.left+4,b.bottom-4],[b.right-4,b.bottom-4]],ov={};
    pts.forEach(function(p){var top=D.elementFromPoint(p[0],p[1]);if(top&&!det.contains(top))ov['cobre:'+(top.className||top.tagName)]=1;
      D.elementsFromPoint(p[0],p[1]).forEach(function(e){if(det.contains(e)||e.contains(det))return;var fx=fixo(e,W);if(fx)ov['fixo:'+(fx.className||fx.tagName)]=1;});});
    r.ov=Object.keys(ov);
    sm.click();await esp(120);var nv=det.querySelector('nav'),nb=nv.getBoundingClientRect();
    r.open=det.open;r.ph=Math.round(nb.height);r.pin=nb.top>=0&&nb.left>=0&&nb.right<=w+0.5&&nb.bottom<=b.top;
    var c=D.elementFromPoint(nb.left+nb.width/2,nb.top+Math.min(nb.height/2,60));r.phit=!!(c&&nv.contains(c));
    D.body.click();await esp(60);r.fechaFora=!det.open;
    sm.click();await esp(60);f.style.width='1600px';await esp(150);W.dispatchEvent(new Event('resize'));await esp(60);r.fechaResize=!det.open;f.style.width=w+'px';await esp(60);
    if(det.open){det.open=false}
   }else r.pill=false;
   res.push(r);}}
 document.title=JSON.stringify(res);}
run();</script>''' % (json.dumps(larg), json.dumps(alturas))
(d / '_out.html').write_text(outer)
o = subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--window-size=1700,1000',
                    '--allow-file-access-from-files', '--virtual-time-budget=400000', '--dump-dom', (d / '_out.html').as_uri()],
                   capture_output=True, text=True, timeout=600).stdout
t = html.unescape(re.search(r'<title>(.*?)</title>', o, re.S).group(1))
saida.write_text(t)
res = json.loads(t)
for r in res:
    pill = r['pill']
    ok = (r['col'] and not pill and r['top'] == 0) or (pill and not r['col'] and r['top'] == 0 and r['open'] and r['ph'] > 150 and r['pin'] and r['phit'] and not r['ov'] and r['fechaFora'] and r['fechaResize'])
    r['ok'] = ok
bad = [r for r in res if not r['ok']]
print(f'{len(res)} medições, {len(bad)} com problema')
for r in bad[:40]: print(r)
for h in alturas:
    seg = [r for r in res if r['h'] == h]
    modos = []
    for r in seg:
        m = 'coluna' if r['col'] else ('botão' if r['pill'] else 'nada')
        if not modos or modos[-1][0] != m: modos.append([m, r['w'], r['w']])
        else: modos[-1][2] = r['w']
    print(h, ' | '.join(f'{m} {a}–{b}' for m, a, b in modos))
