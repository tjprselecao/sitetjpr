"""build-release5.py → release 5 (ajuste visual), propostas A, B e C, a partir da release 4 · proposta A.

Referência: padrão visual de serviços do TJPR (ServiceNow · Central do Colaborador, servicenow.tst.tjpr.jus.br/esc),
tema extraído do CSS do portal e dos prints da home, de um artigo e do menu de catálogo.
  · títulos em Open Sans (600/700), texto em Lato, cor de texto #002A3A
  · cantos de 1 px ("arredondadas com 1 px, para não parecerem arredondadas")
  · degradê padrão linear-gradient(#002A3A, #2F969E); topo com brilho azul médio embaixo
  · cores prioritárias: azul-escuro #002A3A, azul médio #008C95/#2F969E, verde #49C5B1
  · superfícies: fundo #F1F1F1, painéis brancos com sombra suave, cabeçalho de painel com divisória
O portal www.tjpr.jus.br já carrega Open Sans e Lato; nada é importado no conteúdo publicado.
As prévias (previa-*.html) carregam as duas fontes do Google Fonts só para visualizar fora do portal.

Só CSS, acrescentado no fim do <style> do conteúdo: HTML, textos, ids e scripts ficam iguais à release 4 A.
Acessibilidade (escolha do usuário): texto de link continua em #00717A e sublinhado no corpo do texto (#008C95 só em
botões, ícones e fundos); marcadores redondos (números de passo, pontos) continuam redondos; o resto vai para 1 px.
Texto sobre o degradê só onde o fundo garante contraste (o degradê termina antes do #2F969E puro atrás de texto pequeno).

A1/A2 (a partir da A): cores prioritárias; amarelo só em sinais. A1 troca o amarelo decorativo por verde;
    A2 por azul médio + degradê padrão nas aberturas de seção, verde só em destaques pequenos.
A · fiel ao ESC: cabeçalho de seção com divisória, texto 16 px, topo com brilho azul médio. Sem fundo cinza nem moldura
    de painel: no portal o conteúdo já fica dentro de uma área branca (pedido do usuário após a escolha da A).
B · equilíbrio: layout atual; troca fontes e cantos, degradê no topo e na barra de abertura de cada seção.
C · institucional forte: degradê dominante (topo e faixas de abertura das seções), cartões planos com borda de 1 px.
"""
import pathlib, re
D = pathlib.Path(__file__).parent
BASE = D.parent / 'release4' / 'estagiario-release4-A.html'
ROOT = '#tjpr-estagio-conteudo'
P = ROOT + '.r5.r5'        # classe dobrada: vence as regras .v44/.v-o já existentes sem !important
Z = lambda px: f'calc({px}px*var(--z,1))'
DEGRADE = 'linear-gradient(#002A3A,#2F969E)'
DEGRADE_TXT = 'linear-gradient(#002A3A 30%,#2F969E 150%)'   # atrás de texto: para em ~#226F79 (branco 5,6:1)
FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;1,400&amp;'
          'family=Open+Sans:wght@600;700&amp;display=swap" rel="stylesheet">')


def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


def circulos(s):
    """Seletores que hoje são redondos (border-radius:50%) continuam redondos depois da regra geral de 1 px."""
    st = ' '.join(x for x in re.findall(r'<style[^>]*>(.*?)</style>', s, re.S) if 'body{margin:40px' not in x)
    st = re.sub(r'/\*.*?\*/', '', st, flags=re.S)
    sels = []
    for m in re.finditer(r'([^{}]+)\{[^{}]*border-radius:\s*50%[^{}]*\}', st):
        for x in m.group(1).split(','):
            x = x.strip()
            if x.startswith(ROOT) and x not in sels:
                sels.append(P + x[len(ROOT):])
    assert len(sels) > 40, len(sels)
    return ',\n'.join(sels) + '{border-radius:50%!important}\n'


COMUM = f'''/* ===== [r5] ajuste visual · padrão de serviços do TJPR (ServiceNow/ESC) ===== */
{P}{{font-family:"Lato",Arial,Helvetica,sans-serif;color:#233a43}}
{P} :is(h2,h3,h4,h5,h6),{P} .h4{{font-family:"Open Sans",Arial,Helvetica,sans-serif;font-weight:600;letter-spacing:0}}
{P} .hero2 h2{{font-weight:700}}
{P} *,{P} *::before,{P} *::after{{border-radius:1px!important}}
{P}{{--r:1px}}
{P} .btn{{font-weight:700}}
'''

A = f'''/* [r5] proposta A · fiel ao ESC (sem moldura própria: no portal o conteúdo já fica numa área branca) */
{P}{{color:#002A3A}}
{P} .hero2{{margin:0 0 32px;background:radial-gradient(65% 110% at 50% 100%,#3d8f97 0%,#1f5a66 42%,#0f3646 78%,#0b2f3d 100%);box-shadow:none}}
{P} .bh,{P} .cover .bh{{margin:0 0 28px;padding:28px 0 20px;border:0;border-bottom:1px solid #e1e8eb;background:none}}
{P} .bh h3{{color:#002A3A;font-size:{Z(28)};line-height:1.25;font-weight:600}}
{P} .sbh h4{{color:#002A3A;font-size:{Z(20)};font-weight:600}}
{P} :is(.t,.ans,.ddq-b,.ck-w,.cr) :is(p,li):not([class]){{font-size:{Z(16)};line-height:1.6}}
{P} :is(.ddq,.pdS-box,.cr,.dc){{box-shadow:none}}
'''

B = f'''/* [r5] proposta B · equilíbrio */
{P} .hero2{{background:{DEGRADE_TXT}}}
{P} .bh,{P} .cover .bh{{border-top:6px solid #2F969E;border-image:linear-gradient(90deg,#002A3A,#2F969E 70%,#49C5B1) 1}}
{P} .bh h3{{color:#002A3A}}
'''

C = f'''/* [r5] proposta C · institucional forte */
{P} .hero2{{background:{DEGRADE_TXT};box-shadow:none}}
{P} .bh,{P} .cover .bh{{margin:0 0 32px;padding:28px 32px;border:0;background:{DEGRADE_TXT};color:#fff}}
{P} .bh :is(h3,p,.bh-eye){{color:#fff}}
{P} .bh .bh-eye{{color:#bfe9e1}}
{P} .bh .bh-num{{color:#eeb134}}
{P} .bh .bh-ico{{color:#fff;background:rgba(255,255,255,.12);box-shadow:none}}
{P} .bh .bh-ico svg{{color:#fff}}
{P} :is(.ddq,.pdS-box,.cr,.dc,.relq){{border:1px solid #b7c1c6;box-shadow:none}}
{P} .sbn{{background:#002A3A;color:#fff}}
@container est (max-width:600px){{{P} .bh,{P} .cover .bh{{padding:20px 16px}}}}
'''


# ---- A1 / A2: cores prioritárias (azul-escuro, azul médio, verde); amarelo só como sinal (aviso, prazo, atenção, dica)
SINAIS = ('.notice.warn', '.apR-warn', '.pdS .aten', '.badge.prazo', '.tip', '.dica', '.apB-w', '#tjpr-estagio-recesso')
RESTAURA = (',\n'.join(f'{P} {x}' for x in SINAIS)
            + '{--gold:#eeb134;--gold-t:#fcf0d4;--goldtxt:#7a5300;--gold-i:#8f6200}\n')
A1 = f'''/* [r5] A1 · verde no lugar do amarelo decorativo */
{P}{{--gold:var(--mint);--gold-t:var(--mint-t);--goldtxt:var(--mint-i);--gold-i:var(--mint-i)}}
{P} .gold{{--c:var(--mint);--ci:var(--mint-i);--ct:var(--mint-t);--co:var(--navy)}}
{P} .blk.gold{{--c:var(--navy);--ci:var(--navy-i);--ct:var(--navy-t);--co:#fff}}
{P} .slate{{--c:var(--teal);--ci:var(--teal-i);--ct:var(--teal-t);--co:#fff}}
{P} .ck li::before{{border-color:var(--teal-i)}}
{P} #tjpr-cmd .cmd-o.acao .cmd-ic{{background:var(--mint-t);color:var(--mint-i)}}
/* amarelo reservado a sinais */
''' + RESTAURA
A2 = f'''/* [r5] A2 · azul + degradê padrão; verde só em destaques pequenos */
{P}{{--gold:var(--mint);--gold-t:var(--teal-t);--goldtxt:var(--teal-i);--gold-i:var(--teal-i)}}
{P} .gold,{P} .slate{{--c:var(--teal);--ci:var(--teal-i);--ct:var(--teal-t);--co:#fff}}
{P} .blk{{--c:var(--navy);--ci:var(--navy-i);--ct:var(--navy-t);--co:#fff}}
{P} .bh,{P} .cover .bh{{border-bottom:0;background:linear-gradient(90deg,#002A3A,#2F969E 60%,#49C5B1) left bottom/100% 3px no-repeat}}
{P} .bh .bh-ico{{background:{DEGRADE};color:#fff}}
{P} .bh .bh-num{{background:{DEGRADE};-webkit-background-clip:text;background-clip:text;color:transparent}}
{P} .ck li::before{{border-color:var(--teal-i)}}
{P} #tjpr-cmd .cmd-o.acao .cmd-ic{{background:var(--teal-t);color:var(--teal-i)}}
/* amarelo reservado a sinais */
''' + RESTAURA


def previa(s):
    i = s.index('<div class="v-o')
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta content="width=device-width,initial-scale=1" name="viewport">'
            f'<title>Prévia · release 5</title>{FONTES}</head><body style="margin:0;background:#fff">' + s[i:] + '</body></html>')


base = BASE.read_text(encoding='utf-8')
RODA = circulos(base)
for v, extra in (('A', A), ('B', B), ('C', C), ('A1', A + A1), ('A2', A + A2)):
    s = troca(base, ' r4 r4-a"', f' r4 r4-a r5 r5-{v.lower()}"')
    a = s.index('<style', s.index('id="tjpr-estagio-conteudo"'))
    b = s.index('</style>', a)
    s = s[:b] + COMUM + extra + '/* [r5] marcadores redondos continuam redondos */\n' + RODA + s[b:]
    for pref, txt in (('', s), ('previa-', previa(s))):
        with open(D / f'{pref}estagiario-release5-{v}.html', 'w', encoding='utf-8', newline='\n') as f:
            f.write(txt)
print('ok')
