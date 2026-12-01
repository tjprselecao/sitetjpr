"""build-release6.py → release 6, propostas A e B, a partir da release 5 · A original.

Segue esc-referencia/Sugestoes.pdf (comunicação do TJPR, referência: Central do Colaborador). Item 1 (menus do portal) fica
fora da página. Só CSS acrescentado ao fim do <style> do conteúdo; HTML, textos e scripts iguais à release 5 · A.

2. Topo: degradê liso (bordas escuras, azul-petróleo no centro), sem círculos/pontos; título e subtítulo centralizados, brancos.
   O centro é um pouco mais escuro que o da Central para o texto branco pequeno manter 4,5:1.
3. Busca em pílula, mais larga, sem o atalho "Ctrl K".
4. Títulos de seção e de subseção: azul-marinho, seminegrito, linha cinza abaixo; número grande da etapa mantido (petróleo).
5. Cores: azul-petróleo #008C95 e azul-marinho #002A3A. Amarelo/laranja/vermelho só em alertas, prazos e dicas. Elementos
   coloridos decorativos ficam apenas no bloco-resumo "O que é o estágio" (pedido do usuário).
6. Cards: fundo branco, sombra suave, cantos de 1 px, sem bordas coloridas; ícones em círculo cinza-claro.
7. Inscrições: bloco branco com título e linha, e os três cards.
Recesso (temporário): aviso em azul (#002A3A / #E3EAED), pedido do usuário.

A · cards separados: cada card com a própria sombra; inscrições em blocos com imagem de fundo + película azul (modelo
    "Links rápidos"). Imagens: insc-pos, insc-grad, insc-medio (documents/d/departamento-administrativo/, 1200×600 WebP).
A-esq · igual à A, com título, subtítulo, busca e "Quem é você" do topo alinhados à esquerda.
    No checklist 2.4, só a 1ª sanfona aberta e as sanfonas só com o título (sem a linha "… · N itens").
    Indicador de abrir/fechar igual ao da 2.1 (círculo com seta, mesmo hover).
B · painéis agrupados: itens dentro de um painel branco, divididos por linhas cinza (modelo "Minhas pendências");
    inscrições em cards brancos com ícone em círculo cinza.
"""
import pathlib, re
D = pathlib.Path(__file__).parent
BASE = D.parent / 'release5' / 'estagiario-release5-A.html'
ROOT = '#tjpr-estagio-conteudo'
P = ROOT + '.r6.r6.r6'
Z = lambda px: f'calc({px}px*var(--z,1))'
SH = '0 .2rem .8rem rgba(23,40,52,.12)'
CINZA = '#F1F1F1'
LINHA = '#e1e8eb'
FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;1,400&amp;'
          'family=Open+Sans:wght@600;700&amp;display=swap" rel="stylesheet">')
ALERTAS = ('.notice.warn', '.notice.alert', '.apR-warn', '.pdS .aten', '.pdS .imp', '.badge.prazo', '.tip', '.dica', '.apB-w')
RESUMO = '#tjpr-estagio-programa'
ICONE_CIRC = f'background:{CINZA}!important;color:#008C95!important;border-radius:50%!important;box-shadow:none'


def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


COMUM = f'''/* ===== [r6] Sugestões da comunicação (Central do Colaborador) ===== */
/* 5 · cores: amarelo decorativo vira petróleo; volta só em alertas e no bloco-resumo */
{P}{{--gold:#7ab9bf;--gold-t:var(--teal-t);--goldtxt:var(--teal-i);--gold-i:var(--teal-i)}}
{P} :is(.gold,.mint,.slate,.c4):not({RESUMO} *){{--c:var(--teal);--ci:var(--teal-i);--ct:var(--teal-t);--co:#fff}}
{P} {RESUMO},{P} :is({','.join(ALERTAS)}){{--gold:#eeb134;--gold-t:#fcf0d4;--goldtxt:#7a5300;--gold-i:#8f6200}}
{P} .ck li::before{{border-color:var(--teal-i)}}
/* recesso (temporário): azul do tribunal */
{P} #tjpr-estagio-recesso{{border-color:#002A3A;background:#E3EAED}}
{P} #tjpr-estagio-recesso>svg{{color:#002A3A}}
/* 2 · topo: degradê liso, centralizado, sem decoração */
{P} .hero2{{text-align:center;background:radial-gradient(70% 130% at 50% 100%,#08757e 0%,#075c68 38%,#053d4d 72%,#022a39 100%);box-shadow:none}}
{P} .hero2>svg,{P} .hero2::before,{P} .hero2::after{{display:none}}
/* bloco-resumo: sem os semicírculos decorativos (pedido do usuário); o fundo continua liso */
{P} .oq-c::before,{P} .oq-c::after{{display:none}}
{P} .hero2 .h2-l{{max-width:none;margin:0 auto}}
{P} .hero2 h2,{P} .hero2 .lead{{margin-left:auto;margin-right:auto;color:#fff;text-wrap:balance}}
{P} .hero2 .h2-r{{text-align:center}}
/* 3 · busca em pílula, mais larga, sem atalho */
{P} .hsearch{{max-width:min(100%,920px);margin-left:auto;margin-right:auto}}
/* perfis: rótulo em caixa normal; com um perfil escolhido, o painel do roteiro emenda no topo (a borda cinza "contém" o conteúdo) */
{P} .pfo-h{{text-transform:none;letter-spacing:0;font-size:{Z(15)};font-weight:600}}
{P}.pf-on .hero2{{margin-bottom:0}}
{P} .hsearch .cmd-trigger{{min-height:52px;padding:12px 24px;border-radius:999px!important;background:#fff;box-shadow:none;text-align:left}}
{P} .hsearch .cmd-trigger:hover{{transform:none;box-shadow:0 0 0 3px rgba(255,255,255,.35)}}
{P} .hsearch .cmd-kbd{{display:none}}
/* 4 · títulos: marinho, seminegrito, linha cinza abaixo */
{P} .bh-ico{{{ICONE_CIRC}}}
{P} .bh-num{{color:#008C95}}
{P} .bh-eye{{color:var(--teal-i)}}
{P} .sb{{border-top:0}}
{P} .sbh{{padding:24px 0 16px;border-top:0;border-bottom:1px solid {LINHA}}}
{P} .sbh .sbn{{color:#002A3A}}
{P} .sbh h4{{color:#002A3A;font-weight:600}}
/* 6 · cards: branco, sombra suave, sem borda colorida, ícone em círculo cinza */
{P} .ddq>summary>span:first-child,{P} .lrow-h>span,{P} .rvc>header span,{P} .isx-h>span{{{ICONE_CIRC}}}
{P} .lrow-h{{background:#fff}}
{P} .lrow-h :is(b,strong,h5,p){{color:#002A3A}}
{P} .rvc{{border:0;box-shadow:{SH}}}
{P} .pdS-box.sis,{P} .cr{{border:0;background:#fff;box-shadow:{SH}}}
{P} .balc .r{{border:0!important;background:#fff;box-shadow:{SH}}}
{P} .balc .r>:first-child{{background:#fff;color:#002A3A}}
{P} .balc .r>:first-child :is(h4,h5,h6,b,strong,p){{color:#002A3A}}
{P} .balc .r .code{{background:var(--teal-t);color:var(--teal-i)}}
/* divisória da coluna de título dos cards: linha lisa que termina antes das bordas (não encosta na emenda entre cards) */
{P} :is(.lrow-h,.balc .r>:first-child){{border-right:0;background:linear-gradient({LINHA},{LINHA}) right center/1px calc(100% - 48px) no-repeat,#fff}}
@container est (max-width:760px){{{P} :is(.lrow-h,.balc .r>:first-child){{background:linear-gradient({LINHA},{LINHA}) center bottom/calc(100% - 40px) 1px no-repeat,#fff}}}}
/* 1.1 etapas: painel de altura fixa (a do passo mais longo ou a da lista à esquerda); os botões não pulam.
   Os passos ficam empilhados na mesma célula; os inativos só ficam invisíveis. Com a busca ativa, vale o comportamento original. */
{P}.bx-js:not(.bx-on) .etC-ps{{display:grid}}
{P}.bx-js:not(.bx-on) .etC-ps>.etC-p{{grid-area:1/1;height:auto}}
{P}.bx-js:not(.bx-on) .etC-ps>.etC-p[hidden]{{display:flex!important;visibility:hidden}}
/* 7 · inscrições: bloco branco com título e linha */
{P} .isx{{padding:0 24px 24px;background:#fff;color:#002A3A;box-shadow:{SH}}}
{P} .isx::before{{display:none}}
{P} .isx-h{{margin:0 -24px 20px;padding:20px 24px;border-bottom:1px solid {LINHA}}}
{P} .isx-h h3{{color:#002A3A;font-weight:600}}
{P} .isx-h .bh-eye{{color:var(--teal-i)}}
'''

A = f'''/* [r6] A · cards separados; inscrições em blocos com degradê azul */
{P} .ddq{{background:#fff;box-shadow:{SH}}}
{P} .ddq+.ddq{{margin-top:12px;border-top:0}}
{P} .lrow{{background:#fff;box-shadow:{SH}}}
{P} .lrow+.lrow{{margin-top:16px;border-top:0}}
{P} :is(.lrows,.ddqs,.bals){{border:0;background:none;box-shadow:none}}
{P} .isx li a{{position:relative;min-height:128px;align-content:end;padding:20px;border:0;background:linear-gradient(rgba(0,42,58,.10),rgba(0,42,58,.55) 45%,rgba(0,42,58,.92) 78%),var(--img,linear-gradient(#2F969E,#002A3A)) center 30%/cover no-repeat,#002A3A;color:#fff;box-shadow:none}}
/* imagens decorativas (1200×600, WebP) geradas para as inscrições; a película escura garante o contraste do texto branco */
{P} .isx li:nth-child(1) a{{--img:url("https://www.tjpr.jus.br/documents/d/departamento-administrativo/insc-pos")}}
{P} .isx li:nth-child(2) a{{--img:url("https://www.tjpr.jus.br/documents/d/departamento-administrativo/insc-grad")}}
{P} .isx li:nth-child(3) a{{--img:url("https://www.tjpr.jus.br/documents/d/departamento-administrativo/insc-medio")}}
{P} .isx li a :is(b,small){{color:#fff}}
{P} .isx li a>span:first-child{{background:rgba(255,255,255,.16)!important;color:#fff!important;border-radius:50%!important}}
{P} .isx li a>svg:last-child{{position:absolute;top:16px;right:16px;color:#fff}}
{P} .isx li a:hover{{background:linear-gradient(rgba(0,42,58,0),rgba(0,42,58,.45) 45%,rgba(0,42,58,.9) 78%),var(--img,linear-gradient(#008C95,#002A3A)) center 30%/cover no-repeat,#002A3A}}
'''

B = f'''/* [r6] B · painéis agrupados com divisórias; inscrições em cards brancos */
{P} :is(.lrows,.ddqs,.bals){{padding:0 24px;border:0;background:#fff;box-shadow:{SH}}}
{P} .ddq{{background:#fff;box-shadow:none}}
{P} .ddq>summary{{padding-left:0;padding-right:0}}
{P} .ddq+.ddq,{P} .lrow+.lrow{{border-top:1px solid {LINHA}}}
{P} .lrow{{background:#fff}}
{P} .lrow-h{{padding-left:0}}
{P} .bals .balc+.balc{{border-top:1px solid {LINHA}}}
{P} .bals .balc .r{{box-shadow:none}}
{P} .isx li a{{border:1px solid {LINHA};background:#fff;color:#002A3A;box-shadow:none}}
{P} .isx li a :is(b){{color:#002A3A}}
{P} .isx li a small{{color:var(--muted)}}
{P} .isx li a>span:first-child{{{ICONE_CIRC}}}
{P} .isx li a>svg:last-child{{color:#008C95}}
{P} .isx li a:hover{{border-color:#7ab9bf}}
'''


ESQ = f'''/* [r6] A-esq · igual à A, com o topo alinhado à esquerda (pedido do usuário) */
{P} .hero2{{text-align:left}}
{P} .hero2 .h2-l,{P} .hero2 h2,{P} .hero2 .lead,{P} .hsearch{{margin-left:0;margin-right:auto}}
{P} .hero2 .h2-r{{text-align:left}}
{P} .ckA-f>summary::after{{display:none}}
{P} .ckA-f>summary .ind{{margin-left:auto}}
'''


def checklist_esq(s):
    """A-esq: checklist 2.4 com só a 1ª sanfona aberta e sem os subtítulos (repetiam o que está logo abaixo)."""
    i = s.index('<div class="ckA">')
    j = s.index('</div>\n</div>', s.index('Para conversar com o supervisor', i))
    bloco = s[i:j]
    abertas = re.findall(r'<details class="ckA-f"[^>]*open=""', bloco)
    assert len(abertas) == 2, len(abertas)
    k = bloco.index(abertas[1], bloco.index(abertas[0]) + 1)   # as duas tags são idênticas: pega a 2ª
    bloco = bloco[:k] + abertas[1].replace(' open=""', '') + bloco[k + len(abertas[1]):]
    bloco, n = re.subn(r'(<span class="ckA-t"><b>[^<]+</b>)<small>[^<]*</small>', r'\1', bloco)
    assert n == 6, n
    # indicador de sanfona igual ao da 2.1 (círculo com seta; hover e aberto herdados das regras .i-a .ind da página)
    IND = ('<span aria-hidden="true" class="ind"><span class="ind-t"><i>Ver itens</i><i>Fechar</i></span>'
           '<svg aria-hidden="true" fill="none" focusable="false" height="16" stroke="currentColor" stroke-linecap="round" '
           'stroke-linejoin="round" stroke-width="2" viewbox="0 0 24 24" width="16" xmlns="http://www.w3.org/2000/svg">'
           '<path d="m6 9 6 6 6-6"></path></svg></span>')
    bloco, n = re.subn(r'(<span class="ckA-t"><b>[^<]+</b></span>)</summary>', r'\1' + IND + '</summary>', bloco)
    assert n == 6, n
    return s[:i] + bloco + s[j:]

def previa(s):
    i = s.index('<div class="v-o')
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta content="width=device-width,initial-scale=1" name="viewport">'
            f'<title>Prévia · release 6</title>{FONTES}</head><body style="margin:0;background:#fff">' + s[i:] + '</body></html>')



# 2.2 · declarações para unidades e chefias também em PDF editável (gerados por forms/gerar-pdfs.py), no padrão do bloco de candidatos
DOC = 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/'
FIM = '<span aria-hidden="true"> ↗</span><span class="sr"> (abre em nova aba)</span></a>'
PDFS_UNIDADES = (
    ('Declaração de contato infrutífero <span class="fmt">(DOCX, 19 KB)</span>', 'Declaração de contato infrutífero ',
     DOC + 'declaracao-contato-candidato-infrutifero-1', 22),
    ('Declaração de desistência — contato verbal com o candidato <span class="fmt">(DOCX, 18 KB)</span>',
     'Declaração de desistência — contato verbal com o candidato ', DOC + 'declaracao-desistencia-contato-verbal', 13),
)


def pdfs_unidades(s):
    for docx, rotulo, url, kb in PDFS_UNIDADES:
        a = docx + FIM + '</p>'
        s = troca(s, a, docx + FIM + f' ou <a href="{url}" rel="noopener" target="_blank"><span class="sr">{rotulo}</span>'
                  f'em&nbsp;PDF <span class="fmt">({kb} KB)</span>' + FIM + '</p>')
    return s

base = pdfs_unidades(BASE.read_text(encoding='utf-8'))
for v, extra in (('A', A), ('B', B), ('A-esq', A + ESQ)):
    s = troca(base, ' r5 r5-a"', f' r5 r5-a r6 r6-{v.lower()}"')
    a = s.index('<style', s.index('id="tjpr-estagio-conteudo"'))
    b = s.index('</style>', a)
    s = s[:b] + COMUM + extra + s[b:]
    if v == 'A-esq':
        s = checklist_esq(s)
    for pref, txt in (('', s), ('previa-', previa(s))):
        with open(D / f'{pref}estagiario-release6-{v}.html', 'w', encoding='utf-8', newline='\n') as f:
            f.write(txt)
print('ok')
