"""build-release7.py → release 7, versões A e B, a partir da release 6 · A-esq (a que está no ar em /estagiario-novo).

Contexto: a página interna do portal passou a ter a largura toda do miolo (1224 px de conteúdo em telas ≥ 1200 px),
com o cabeçalho do portal fixo no topo (62 px). Conferido no ar em 01/12/2026.

Menu lateral (A e B): volta a navegação flutuante, agora à ESQUERDA, como coluna fixa ao rolar (position: sticky),
mais espaçosa e sem recolher na horizontal (rótulos sempre visíveis, quebram em linhas, nada cortado com reticências).
  · lista as 8 seções; abre só as subseções da seção que está sendo lida (escolha do usuário), acompanhando a rolagem;
  · aparece a partir de "Processos seletivos em andamento"; o topo (título, busca, perfis, roteiro) segue em largura total;
  · reaproveita o script já existente do menu (bloco 5: seção atual, subseção atual, rolagem interna do menu) e a contagem
    da busca (bloco 6); classe "snav" mantida por isso. O visual antigo (trilho à direita que alargava no hover) é todo
    sobrescrito pela classe nova "r7n";
  · padrão ESC: painel branco com sombra suave, cantos de 1 px, título "Nesta página" com linha cinza, ícones e números em
    círculo cinza-claro com petróleo, item atual em petróleo claro com barra petróleo; nada de amarelo decorativo;
  · acessibilidade: <nav> com nome visível ("Nesta página", aria-labelledby); subseções em lista rotulada; item atual
    anunciado com aria-current="location" (mais específico: subseção, senão seção); foco visível de 2 px por dentro;
    área de clique ≥ 32 px; textos acompanham o "Aumentar a fonte" do portal (calc com --z); nada some com 200 % de zoom
    (vira o comportamento de tela estreita); sem animação; oculto na impressão; nenhum elemento vazio (o CMS apaga).
  · em telas largas o botão flutuante "Índice" (.top) sai: o menu tem "Voltar ao topo".
Telas estreitas (contêiner < 1100 px: notebook pequeno, tablet, celular) — pedido do usuário: uma versão para cada sugestão.
  A · botão "Nesta página" fixo embaixo (<details> nativo: funciona sem script e no teclado); abre a mesma lista em painel;
      fecha ao escolher um destino ou com Esc (o foco volta ao botão). Substitui o "Índice" flutuante.
  B · sem menu: fica como na release 6 (índice "A jornada do estágio" e "Voltar ao topo" de cada subseção).

Correções de texto (A e B), pedidas em 01/12/2026:
1. 3.1 · Recesso: sai o item "Recontratação imediata". A FAQ 15 continua transcrevendo o decreto (escolha do usuário).
2. 2.3 · Importante: "período eventualmente estagiado sem contrato não acarretará em pagamento".
3. 2.3 · Atenção (teletrabalho): "comparecimento presencial em dias preestabelecidos, semanais, definidos".
4. 2.2 vira "Desistência da admissão: termos e declarações": título, introdução, nomes dos links (inclusive o texto só para
   leitor de tela dos links "em PDF") e textos deixam claro que são documentos de desistência, recusa ou adiamento da
   admissão. A Autodeclaração racial, que não é desistência, vai para um grupo próprio no fim da 2.2
   ("Outros documentos para candidatos"). Roteiros: "Declarações de desistência" / "Termos de desistência".
5. Valores da bolsa (bloco-resumo do topo e 3.1): auxílio-transporte "por dia estagiado presencialmente".
"""
import pathlib, re
D = pathlib.Path(__file__).parent
BASE = D.parent / 'release6' / 'estagiario-release6-A-esq.html'
P = '#tjpr-estagio-conteudo.r7.r7.r7'
Z = lambda px: f'calc({px}px*var(--z,1))'
SH = '0 .2rem .8rem rgba(23,40,52,.12)'
LINHA = '#e1e8eb'
TIT = 'font-family:"Open Sans",Arial,Helvetica,sans-serif'
TXT = 'font-family:"Lato",Arial,Helvetica,sans-serif'
FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;1,400&amp;'
          'family=Open+Sans:wght@600;700&amp;display=swap" rel="stylesheet">')
LARGO = 1100          # largura do contêiner a partir da qual o menu vira coluna


def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


def svg(w, corpo, sw=2):
    return (f'<svg aria-hidden="true" fill="none" focusable="false" height="{w}" stroke="currentColor" stroke-linecap="round" '
            f'stroke-linejoin="round" stroke-width="{sw}" viewbox="0 0 24 24" width="{w}" xmlns="http://www.w3.org/2000/svg">{corpo}</svg>')


# ---------------------------------------------------------------- menu
IC = {
    'inscricoes': '<rect height="17" rx="2" width="14" x="5" y="4"></rect><path d="M9 4V3h6v1"></path><path d="m9 13 2 2 4-4"></path>',
    'programa': '<circle cx="12" cy="12" r="9"></circle><path d="M12 11v5"></path><path d="M12 7.5v.01"></path>',
    'residencia': '<path d="m12 2 10 5-10 5L2 7z"></path><path d="m2 17 10 5 10-5"></path><path d="m2 12 10 5 10-5"></path>',
    'atendimento': ('<path d="M4 15v-3a8 8 0 0 1 16 0v3"></path><rect height="6" rx="1.5" width="4" x="3" y="13.5"></rect>'
                    '<rect height="6" rx="1.5" width="4" x="17" y="13.5"></rect><path d="M19 19.5v.5a2 2 0 0 1-2 2h-4"></path>'),
    'referencias': ('<path d="M12 3v18M7.5 21h9M4 7h16"></path><path d="M12 5 4 7m8-2 8 2"></path><path d="m4 7-2.5 6a2.5 2.5 0 0 0 5 0z"></path>'
                    '<path d="m20 7-2.5 6a2.5 2.5 0 0 0 5 0z"></path>'),
}
SECOES = [
    ('inscricoes', 'Processos seletivos em andamento', None, []),
    ('programa', 'O que é o estágio', None, []),
    ('selecao', 'Processo seletivo', '1', [('etapas', '1.1', 'Etapas'), ('abertura', '1.2', 'Como solicitar a abertura'),
                                           ('aproveitamento', '1.3', 'Aproveitamento')]),
    ('admissao', 'Convocação e admissão', '2', [('documentacao', '2.1', 'Documentos'), ('termos', '2.2', 'Desistência da admissão'),
                                                ('primeiro-dia', '2.3', 'Antes do primeiro dia'), ('checklist', '2.4', 'Checklist de ambientação')]),
    ('vigencia', 'Durante o estágio', '3', [('rotina', '3.1', 'No dia a dia'), ('recontratacao', '3.2', 'Recontratação'),
                                            ('movimentacoes', '3.3', 'Remanejamento e permuta')]),
    ('residencia', 'Residência e voluntariado', None, [('residencia-juridica', None, 'Residência jurídica'), ('voluntariado', None, 'Serviço voluntário')]),
    ('atendimento', 'Atendimento', None, [('quem-resolve', None, 'Quem resolve?'), ('balcoes', None, 'Balcões virtuais'),
                                          ('contatos', None, 'Outros contatos')]),
    ('referencias', 'Legislação e FAQ', None, [('legislacao', None, 'Legislação'), ('faq', None, 'Perguntas frequentes')]),
]
SETA_CIMA = svg(16, '<path d="M12 19V5"></path><path d="m6 11 6-6 6 6"></path>')
LISTA = svg(18, '<path d="M9 6h11M9 12h11M9 18h11"></path><path d="M4 6h.01M4 12h.01M4 18h.01"></path>', 2.25)
CHEVRON = svg(16, '<path d="m6 15 6-6 6 6"></path>')


def lista_menu():
    h = ['<ul>']
    for sid, rot, num, subs in SECOES:
        ic = num if num else svg(16, IC[sid])
        h.append(f'<li><a href="#tjpr-estagio-{sid}"><span class="ic">{ic}</span><span class="lb">{rot}</span></a></li>')
        if subs:
            h.append(f'<li class="subs" data-for="tjpr-estagio-{sid}"><ul aria-label="Subseções de {rot}">')
            for ssid, n, srot in subs:
                nn = f'<span class="n">{n}</span>' if n else ''
                h.append(f'<li><a href="#tjpr-estagio-{ssid}" tabindex="-1">{nn}<span class="lb">{srot}</span></a></li>')
            h.append('</ul></li>')
    h.append('</ul>')
    return '\n'.join(h)


def menu_lateral():
    return ('<nav aria-labelledby="tjpr-estagio-menu-t" class="snav r7n" id="tjpr-estagio-menu">\n'
            '<p class="r7n-t" id="tjpr-estagio-menu-t">Nesta página</p>\n' + lista_menu() +
            f'\n<p class="r7n-top"><a href="#tjpr-estagio-topo">{SETA_CIMA}Voltar ao topo</a></p>\n</nav>\n')


def menu_celular():
    return ('<details class="r7m" id="tjpr-estagio-menu-m"><summary>' + LISTA + '<span>Nesta página</span>' + CHEVRON + '</summary>\n'
            '<nav aria-label="Nesta página" class="snav r7n r7n-m">\n' + lista_menu() +
            f'\n<p class="r7n-top"><a href="#tjpr-estagio-topo">{SETA_CIMA}Voltar ao topo</a></p>\n</nav>\n</details>\n')


def layout(s, v):
    """Envolve das inscrições até o fim das seções: [menu | conteúdo]."""
    ini = '<section aria-labelledby="tjpr-estagio-inscricoes-t" class="blk navy" id="tjpr-estagio-inscricoes">'
    s = troca(s, ini, '<div class="r7-lay">\n' + menu_lateral() + '<div class="r7-main">\n' + ini)
    fim = '</section>\n<a class="top" href="#tjpr-estagio-indice">'
    s = troca(s, fim, '</section>\n</div>\n</div>\n' + (menu_celular() if v == 'A' else '') + '<a class="top" href="#tjpr-estagio-indice">')
    return s


CSS = f'''/* ===== [r7] menu lateral à esquerda (largura total do miolo do portal) ===== */
{P} .r7-lay{{display:block}}
/* [r7] reserva para as barras fixas do portal: cabeçalho (0–62 px) + trilha "TJPR > Institucional > …" (fixa até 100 px após rolar) */
{P}{{--r7-fixo:124px}}
{P} .snav.r7n,{P} .r7m{{display:none}}
@container est (min-width:{LARGO}px){{
{P} .r7-lay{{display:grid;grid-template-columns:{Z(264)} minmax(0,1fr);column-gap:40px;align-items:start}}
{P} .r7-main{{min-width:0}}
{P} .snav.r7n:not(.r7n-m){{display:block!important;position:sticky;top:var(--r7-fixo);z-index:2;max-height:calc(100vh - var(--r7-fixo) - 16px);overflow-y:auto;overscroll-behavior:contain}}
{P} .top{{display:none!important}}
}}
/* painel (sobrescreve o trilho antigo: posição fixa à direita, largura que abria no hover, rótulos ocultos) */
{P} .snav.r7n{{right:auto;width:auto;margin:0;padding:16px 0 12px;border:0;border-radius:1px;background:#fff;box-shadow:{SH};opacity:1;visibility:visible;transform:none;transition:none;{TXT}}}
{P} .snav.r7n:hover,{P} .snav.r7n:focus-within{{width:auto}}
{P} .snav.r7n .r7n-t{{position:sticky;top:-16px;z-index:3;background:#fff;margin:-16px 0 8px;padding:16px 20px 12px;border-bottom:1px solid {LINHA};color:#002A3A;{TIT};font-size:{Z(15)};font-weight:600;line-height:1.3}}
{P} .snav.r7n ul{{display:block;margin:0;padding:0 8px;list-style:none}}
{P} .snav.r7n li{{position:relative;margin:0;padding:0}}
{P} .snav.r7n li::before{{content:none}}
{P} .snav.r7n a{{position:relative;display:grid;grid-template-columns:28px minmax(0,1fr);gap:12px;align-items:center;min-height:40px;padding:6px 12px;border-radius:1px;background:none;box-shadow:none;color:#002A3A;text-decoration:none;transition:none}}
{P} .snav.r7n .lb{{grid-column:2;max-height:none;padding:0;overflow:visible;opacity:1;color:inherit;font-size:{Z(15)};font-weight:400;line-height:1.3;text-align:left;text-overflow:clip;white-space:normal;overflow-wrap:anywhere}}
{P} .snav.r7n .ic{{grid-column:1;grid-row:1;justify-self:start;width:28px;height:28px;border-radius:50%!important;background:#F1F1F1;box-shadow:none;color:#008C95;{TIT};font-size:{Z(13)};font-weight:700;transition:none}}
{P} .snav.r7n .ic svg{{width:16px;height:16px}}
{P} .snav.r7n a:hover{{background:#F4F8F8}}
{P} .snav.r7n a:hover .lb{{text-decoration:underline;text-underline-offset:3px}}
{P} .snav.r7n a:focus-visible{{outline:2px solid #008C95;outline-offset:-2px}}
{P} .snav.r7n>ul>li.done>a .ic{{background:#E2F2F3;color:#00737A}}
{P} .snav.r7n>ul>li.cur>a{{background:#E2F2F3;box-shadow:inset 3px 0 0 #008C95}}
{P} .snav.r7n>ul>li.cur>a .lb{{font-weight:700}}
{P} .snav.r7n>ul>li.cur>a .ic{{background:#008C95;color:#fff}}
/* subseções: só as da seção atual (o script abre .open), em linha guia cinza */
{P} .snav.r7n li.subs{{display:none;margin:2px 0 6px;padding:0}}
{P} .snav.r7n li.subs.open{{display:block;animation:none}}
{P} .snav.r7n li.subs ul{{padding:0}}
{P} .snav.r7n li.subs.open::before{{content:"";position:absolute;top:2px;bottom:2px;left:25px;right:auto;width:1px;height:auto;background:{LINHA}}}
{P} .snav.r7n li.subs a{{grid-template-columns:auto minmax(0,1fr);gap:8px;align-items:baseline;min-height:32px;padding:6px 12px 6px 40px;color:#566970}}
{P} .snav.r7n li.subs .n{{color:#00737A;{TIT};font-size:{Z(12)};font-weight:600}}
{P} .snav.r7n li.subs .lb{{grid-column:auto;font-size:{Z(14)}}}
{P} .snav.r7n li.subs li.subcur>a{{color:#002A3A}}
{P} .snav.r7n li.subs li.subcur>a .lb{{font-weight:700}}
{P} .snav.r7n li.subs li.subcur>a::before{{content:"";position:absolute;top:8px;bottom:8px;left:24px;width:3px;background:#008C95}}
/* contagem da busca: selo no ícone (regra antiga); seção sem resultados esmaecida */
{P} .snav.r7n li[data-bx-n]:not([data-bx-zero])>a .ic{{position:relative}}
/* voltar ao topo */
{P} .snav.r7n .r7n-top{{position:sticky;bottom:-12px;z-index:3;margin:8px 0 0;padding:12px 20px 12px;border-top:1px solid {LINHA};background:#fff;font-size:{Z(14)}}}
{P} .snav.r7n .r7n-top{{margin-bottom:-12px}}
{P} .snav.r7n .r7n-top a{{display:inline-flex;grid-template-columns:none;gap:8px;min-height:32px;padding:0;color:#00717A;text-decoration:underline;text-underline-offset:3px}}
{P} .snav.r7n .r7n-top a:hover{{background:none;color:#002A3A}}
@media print{{{P} .snav.r7n,{P} .r7m{{display:none!important}}{P} .r7-lay{{display:block}}}}
'''

CSS_A = f'''/* [r7] A · telas estreitas: botão "Nesta página" fixo embaixo, abre a mesma lista (details nativo) */
@container est (max-width:{LARGO - .02}px){{
{P} .r7-main{{padding-bottom:72px}}
{P} .r7m{{display:block;position:fixed;left:50%;bottom:16px;z-index:100;transform:translateX(-50%)}}
{P} .r7m>summary{{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:10px 18px;border-radius:999px;background:#002A3A;color:#fff;box-shadow:0 3px 12px rgba(0,42,58,.25),0 0 0 3px rgba(255,255,255,.9);cursor:pointer;list-style:none;{TIT};font-size:{Z(15)};font-weight:600;line-height:1.2;white-space:nowrap}}
{P} .r7m>summary::-webkit-details-marker{{display:none}}
{P} .r7m>summary::marker{{content:""}}
{P} .r7m>summary:hover{{background:#008C95}}
{P} .r7m>summary:focus-visible{{outline:3px solid #fff;outline-offset:0;box-shadow:0 0 0 6px #008C95}}
{P} .r7m[open]>summary>svg:last-child{{transform:rotate(180deg)}}
/* o painel não usa a animação de abertura dos <details> da página (altura 0 + overflow:hidden escondia o menu ao abrir) */
{P} .r7m::details-content{{block-size:auto;overflow:visible;transition:none}}
/* o release 6 ainda fixa o trilho antigo a partir de 900 px (top:200px; right:16px) e o oculta com !important em telas baixas:
   o painel zera essas regras para não ficar com altura zero nem sumir */
{P} .r7m:not([open]) .snav.r7n-m{{display:none!important}}
{P} .r7m[open] .snav.r7n-m{{display:block!important}}
{P} .r7m .snav.r7n-m{{position:absolute;top:auto;right:auto;left:50%;bottom:calc(100% + 10px);height:auto;min-height:0;width:min(calc(100vw - 32px),400px);max-height:min(560px,calc(100vh - var(--r7-fixo) - 70px));overflow-y:auto;overscroll-behavior:contain;transform:translateX(-50%);box-shadow:0 8px 28px rgba(0,42,58,.28)}}
{P} .top{{display:none!important}}
}}
'''

CSS_BOLSA = f'''/* [r7] valores da bolsa alinhados: cada célula vira coluna e o valor desce para a base
   (o rótulo do auxílio-transporte, "por dia estagiado presencialmente", ocupa duas linhas) */
{P} .bolsa-g>li{{display:flex;flex-direction:column}}
{P} .bolsa-g .bo-k{{margin-bottom:6px}}
{P} .bolsa-g .bo-v{{margin-top:auto}}
'''

CSS_B = f'''/* [r7] B · telas estreitas: sem menu lateral; o botão flutuante antigo ("Índice"/topo) cobre toda a faixa sem coluna
   (o release 6 o escondia a partir de 900 px, quando o trilho antigo aparecia) */
@container est (max-width:{LARGO - .02}px){{
{P} .top{{display:inline-flex!important}}
}}
'''

# ---------------------------------------------------------------- script: subseção atual em todos os menus + aria-current + painel do celular
SCRIPT_SUB_A = ("function marcaSub(linha){var box=R.querySelector('.snav li.subs.open'),atual=null;\n"
                " $$('.snav li.subs li').forEach(function(li){li.classList.remove('subcur');});if(!box)return;\n"
                " $$('a[href^=\"#\"]',box).forEach(function(a){var el=document.getElementById(a.getAttribute('href').slice(1));"
                "if(el&&el.getClientRects().length&&el.getBoundingClientRect().top<=linha)atual=a;});\n"
                " if(atual)atual.parentNode.classList.add('subcur')")
SCRIPT_SUB_B = ("function marcaSub(linha){/* [r7] vale para todos os menus (coluna e painel do celular) */\n"
                " $$('.snav li.subs li').forEach(function(li){li.classList.remove('subcur');});\n"
                " $$('.snav li.subs.open').forEach(function(box){var atual=null;\n"
                " $$('a[href^=\"#\"]',box).forEach(function(a){var el=document.getElementById(a.getAttribute('href').slice(1));"
                "if(el&&el.getClientRects().length&&el.getBoundingClientRect().top<=linha)atual=a;});\n"
                " if(atual)atual.parentNode.classList.add('subcur');});\n"
                " /* [r7] leitor de tela: o item mais específico onde a leitura está */\n"
                " $$('.snav a[aria-current]').forEach(function(a){a.removeAttribute('aria-current');});\n"
                " $$('.snav.r7n').forEach(function(nv){var a=nv.querySelector('li.subcur>a')||nv.querySelector(':scope>ul>li.cur>a');"
                "if(a)a.setAttribute('aria-current','location');})")
SCRIPT_FIM_A = "window.addEventListener('scroll',agendaNav,{passive:true});window.addEventListener('resize',agendaNav);atualiza()"
SCRIPT_FIM_B = (SCRIPT_FIM_A + ";\n/* [r7] painel \"Nesta página\" (telas estreitas): fecha ao escolher um destino ou com Esc */\n"
                "$$('.r7m').forEach(function(d){var sm=d.querySelector('summary');"
                "d.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a[href^=\"#\"]'))d.open=false;});"
                "d.addEventListener('keydown',function(e){if((e.key==='Escape'||e.key==='Esc')&&d.open){d.open=false;if(sm)sm.focus();}});"
                "document.addEventListener('click',function(e){if(d.open&&!d.contains(e.target))d.open=false;});"
                "window.addEventListener('resize',function(){if(d.open&&!d.getClientRects().length)d.open=false;});})")


# ---------------------------------------------------------------- correções de texto
FIM = '<span aria-hidden="true"> ↗</span><span class="sr"> (abre em nova aba)</span></a>'


def textos(s):
    # 1 · 3.1 recesso: sem a recontratação imediata
    s = troca(s, '\n\t<li><b>Recontratação imediata:</b> se não houver interrupção, o recesso não é pago: os períodos já contados continuam '
                 'valendo no novo termo. <span class="ref">(art. 27, § 4º)</span></li>', '')
    # 2 · 2.3 importante
    s = troca(s, 'período eventualmente estagiado não acarretará em pagamento', 'período eventualmente estagiado sem contrato não acarretará em pagamento')
    # 3 · 2.3 teletrabalho
    s = troca(s, 'comparecimento presencial em dias preestabelecidos, definidos', 'comparecimento presencial em dias preestabelecidos, semanais, definidos')
    # 5 · auxílio-transporte
    s = troca(s, 'Auxílio-transporte<small>por dia estagiado</small>', 'Auxílio-transporte<small>por dia estagiado presencialmente</small>', 2)
    # 4 · 2.2 desistência da admissão
    s = troca(s, '<h4>Termos e declarações</h4>\n\n<p>Encontre o documento conforme seu papel no processo seletivo.</p>',
              '<h4>Desistência da admissão: termos e declarações</h4>\n\n<p>Modelos para registrar a desistência, a recusa ou o adiamento da '
              'admissão de candidatos classificados. Encontre o documento conforme seu papel no processo seletivo.</p>')
    for velho, novo in (('Declaração de contato infrutífero ', 'Declaração de desistência por ausência de resposta (contato infrutífero) '),
                        ('Declaração de desistência — contato verbal com o candidato ', 'Declaração de desistência da admissão — contato verbal com o candidato '),
                        ('Termo de desistência formal ', 'Termo de desistência formal da admissão '),
                        ('Termo de opção por recusar a admissão em comarca diversa ', 'Termo de recusa da admissão em comarca diversa ')):
        s = troca(s, f'rel="noopener" target="_blank">{velho}<span class="fmt">', f'rel="noopener" target="_blank">{novo}<span class="fmt">')
        s = troca(s, f'<span class="sr">{velho}</span>em&nbsp;PDF', f'<span class="sr">{novo}</span>em&nbsp;PDF')
    s = troca(s, 'registre a tentativa de contato neste modelo. Preencha,',
              'registre a tentativa de contato neste modelo, para que a vaga passe ao próximo classificado. Preencha,')
    s = troca(s, 'Se o candidato comunicar por telefone que desistiu da vaga, registre a manifestação neste modelo.',
              'Se o candidato comunicar por telefone que desiste da admissão, registre a manifestação neste modelo.')
    s = troca(s, 'Se você deseja desistir formalmente, preencha e assine o termo.', 'Se você deseja desistir formalmente da admissão, preencha e assine o termo.')
    s = troca(s, 'Se você deseja constar no final da lista de classificação, preencha e assine o termo.',
              'Se você deseja adiar a admissão e passar para o final da lista de classificação, preencha e assine o termo.')
    # autodeclaração racial: grupo próprio no fim da 2.2
    i = s.index('<div class="termo">\n<p><a href="https://www.gov.br/pgfn/')
    j = s.index('</div>', s.index('Manual Quesito Cor/Raça', i)) + len('</div>')
    auto = s[i:j]
    s = s[:i].rstrip('\n') + s[j:]
    k = s.index('id="tjpr-estagio-termos-cand"')
    a = s.rfind('<div class="lrow', 0, k)
    cab = s[a:s.index('<div class="lrow-b">', a)]
    novo_cab = (cab.replace('id="tjpr-estagio-termos-cand"', 'id="tjpr-estagio-termos-outros"')
                .replace('<h5>Para candidatos</h5>', '<h5>Outros documentos para candidatos</h5>'))
    # fim do bloco "Para candidatos": fecha a div do lrow contando aberturas e fechamentos
    fim_cand, prof = a, 0
    for m in re.finditer(r'<div\b|</div>', s[a:]):
        prof += 1 if m.group(0) == '<div' else -1
        if prof == 0:
            fim_cand = a + m.end()
            break
    s = s[:fim_cand] + '\n\n' + novo_cab + '<div class="lrow-b">\n' + auto + '\n</div>\n</div>' + s[fim_cand:]
    # roteiros
    s = troca(s, 'href="#tjpr-estagio-termos-unid">Declarações da unidade</a>', 'href="#tjpr-estagio-termos-unid">Declarações de desistência</a>')
    s = troca(s, 'href="#tjpr-estagio-termos-cand">Termos para candidatos</a>', 'href="#tjpr-estagio-termos-cand">Termos de desistência</a>')
    return s


def previa(s, v):
    i = s.index('<div class="v-o')
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta content="width=device-width,initial-scale=1" name="viewport">'
            f'<title>Prévia · release 7 · {v}</title>{FONTES}</head><body style="margin:0;background:#fff">' + s[i:] + '</body></html>')


base = textos(BASE.read_text(encoding='utf-8'))
base = troca(base, SCRIPT_SUB_A, SCRIPT_SUB_B)
base = troca(base, SCRIPT_FIM_A, SCRIPT_FIM_B)
for v in ('A', 'B'):
    s = troca(base, ' r6 r6-a-esq"', f' r6 r6-a-esq r7 r7-{v.lower()}"')
    s = layout(s, v)
    a = s.index('<style', s.index('id="tjpr-estagio-conteudo"'))
    b = s.index('</style>', a)
    s = s[:b] + CSS + CSS_BOLSA + (CSS_A if v == 'A' else CSS_B) + s[b:]
    for pref, txt in (('', s), ('previa-', previa(s, v))):
        with open(D / f'{pref}estagiario-release7-{v}.html', 'w', encoding='utf-8', newline='\n') as f:
            f.write(txt)
print('ok')
