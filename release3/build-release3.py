"""build-release3.py → release 3, A e B (e prévias/render), a partir da release 2.

A · com a navegação flutuante (menu lateral).
B · sem menu flutuante; "Voltar ao topo" no fim de cada subseção.

1. Seleção de perfil no topo só navega (21/10/2026): usuários se confundiam com a página "apagando" ao escolher um perfil.
   Escolher o perfil continua marcando o botão e mostrando o "Seu roteiro" (links). Ficam desligados, só no CSS e comentados
   com [r3], sem mexer no script:
   - esmaecimento do conteúdo de outros perfis (.pf-miss: opacidade e saturação);
   - esmaecimento de seções e de links do índice, da trilha, do rodapé e do menu lateral sem nada para o perfil (.pf-zero);
   - selo "Para você" e marca dourada nos itens e títulos do perfil (.pf-hit, .sb-hit);
   - barra flutuante "Destacando para X · n itens" (#tjpr-estagio-pfbar.on; na B ela já não aparecia).
   O script continua pondo as classes; sem as regras, elas não têm efeito. O esmaecimento da busca ([data-bx-zero]) fica:
   nas três regras que juntam busca e perfil, só a parte do perfil é comentada.
   Comentários sobrevivem ao editor do portal (Backup 261014 conservou os do HTML e do script); se ele apagasse os do CSS,
   as regras sumiriam junto, com o mesmo resultado.
2. 1.1 Etapas do processo seletivo (21/10/2026): os traços da barra de progresso de cada passo viram pontos clicáveis.
   Cada <i> fica dentro de um <a data-tab="pN" href="#tjpr-estagio-passo-N">: o script de abas já existente liga todo
   [data-tab] do grupo "etapas" (troca o passo sem rolar, por causa do data-noscroll). Sem script, o href leva ao passo.
   O .on do preenchimento continua no <i>; o script só alterna .on no <a>, que não tem estilo. Visual igual: área de clique
   de 24 px de altura por padding/margem negativa, sem mexer no layout; ao passar o mouse, cursor de mão e traço mais escuro;
   title com o nome do passo. A barra continua aria-hidden e os links ficam fora do Tab (tabindex="-1"): teclado e leitor de
   tela já têm a lista de passos ao lado (tablist), que faz o mesmo. Nenhum elemento vazio novo: <a> contém o <i>.
3. Tutoriais 1.2 (abertura no SEI) e de movimentação no Hércules (21/10/2026): o mesmo nos traços .hx-pr (5 passos).
   Diferença: esses tutoriais não têm lista de passos, só "Anterior"/"Próximo passo". Aqui a barra é o único jeito de
   ir direto a um passo; então os links são acessíveis: a barra deixa de ser aria-hidden e vira um grupo ("Ir para o
   passo"), cada link tem nome ("Passo 3 de 5: Incluir documento", aria-label e title) e o atual leva aria-current="step".
   Ao trocar de passo, o painel antigo some com o foco dentro; o script já tinha um tratador que leva o foco ao "Passo N
   de 5" do novo painel para "Anterior/Próximo" (bloco v50). Só o seletor dele foi ampliado para incluir a barra; nenhum
   script novo.
5. Novo 3.2 "Recontratação de estagiários" (23/10/2026), logo acima de "Remanejamento e permuta", que passa a 3.3.
   Mesmos componentes do 1.3 (apR-in, apR-como, apR-regra, apR-warn); os passos são uma lista ordenada em uma coluna,
   rotulada "Passo N" (o 1.3 usa "Opção N" em duas colunas). Links: Decreto Judiciário nº 345/2019 com o mesmo endereço
   do bloco Legislação (nova aba, avisada ao leitor de tela) e "documentação de uma nova admissão" para o 2.1 (âncora
   interna). Também: item no menu lateral (A), "Voltar ao topo" no fim (B), "Recontratação" nos roteiros de unidades e de
   estagiários, resumo da etapa 3 na trilha e o comentário do script que citava o tutorial "3.2". Links para o novo bloco
   no tema "Renovação e mudança de curso" e na FAQ 31.
"""
import re, pathlib
D = pathlib.Path(__file__).parent
R2 = D.parent / 'release2'
PERFIL = re.compile(r'pf-miss|pf-hit|sb-hit|pf-zero|#tjpr-estagio-pfbar\.on\b')
AVISO = ('/* [r3] Release 3: a seleção de perfil no topo só navega (marca o botão e mostra o "Seu roteiro"). O esmaecimento, '
         'o selo "Para você" e a barra "Destacando para…" ficaram desligados nas regras comentadas com [r3]. */\n')


def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


def comenta(css):
    n = [0, 0]
    def regra(m):
        sel, corpo = m.group(1), m.group(2)
        if not PERFIL.search(sel):
            return m.group(0)
        partes = sel.split(',')
        fica = [p for p in partes if not PERFIL.search(p)]
        if not fica:                                   # regra só do perfil: comentada inteira
            n[0] += 1
            return f'/*[r3] {sel}{{{corpo}}} */'
        n[1] += 1                                      # regra mista (busca + perfil): comenta só os seletores do perfil
        sai = ','.join(p for p in partes if PERFIL.search(p))
        return f'{",".join(fica)}/*[r3] ,{sai} */{{{corpo}}}'
    css = re.sub(r'(?<=[{}\n])([^{}@\n/][^{}@/]*)\{([^{}]*)\}', regra, css)
    return css, n


def release3(s):
    total = [0, 0]
    def bloco(m):
        css, n = comenta(m.group(2))
        aviso = AVISO if total == [0, 0] and n != [0, 0] else ''   # o aviso vai antes do primeiro bloco com regras de perfil
        total[0] += n[0]; total[1] += n[1]
        return m.group(1) + aviso + css + m.group(3)
    s = re.sub(r'(<style[^>]*>)(.*?)(</style>)', bloco, s, flags=re.S)
    assert total == [15, 3], total
    for m in re.finditer(r'<style[^>]*>(.*?)</style>', s, re.S):
        vivo = re.sub(r'/\*.*?\*/', '', m.group(1), flags=re.S)
        assert not PERFIL.search(vivo), 'regra de perfil ainda ativa'
    return s


CSS_BARRA = ('#tjpr-estagio-conteudo.e-c .etC-bar a{display:block;padding:10px 0;margin:-10px 0;cursor:pointer;text-decoration:none}\n'
             '#tjpr-estagio-conteudo.e-c .etC-bar a i{display:block}\n'
             '#tjpr-estagio-conteudo.e-c .etC-bar a:hover i{background:#b9c9ce}\n'
             '#tjpr-estagio-conteudo.e-c .etC-bar a:hover i.on{background:var(--navy)}\n')
def barra(s):
    g = s.index('data-tabs="etapas"'); fim = s.index('<div class="etC-ps">', g)
    nomes = dict(re.findall(r'<a data-tab="(p\d+)" href="#tjpr-estagio-passo-\d+" role="tab"><span class="sn">\d+</span><span>([^<]*)</span></a>',
                            s[g:fim]))
    assert len(nomes) == 10, len(nomes)
    def uma(m):
        k = 0
        def seg(i):
            nonlocal k
            k += 1
            return (f'<a data-tab="p{k}" href="#tjpr-estagio-passo-{k}" tabindex="-1" title="Passo {k} · {nomes[f"p{k}"]}">'
                    f'{i.group(0)}</a>')
        miolo = re.sub(r'<i(?: class="on")?></i>', seg, m.group(2))
        assert k == 10, k
        return m.group(1) + miolo + m.group(3)
    s, n = re.subn(r'(<div class="etC-bar" aria-hidden="true">)(.*?)(</div>)', uma, s)
    assert n == 10, n
    k = s.index('</style>', s.index('id="tjpr-estagio-conteudo"'))
    return s[:k] + CSS_BARRA + s[k:]


CSS_TUTORIAL = ('#tjpr-estagio-conteudo .hx-pr a{flex:1;display:block;padding:10px 0;margin:-10px 0;cursor:pointer;text-decoration:none}\n'
                '#tjpr-estagio-conteudo .hx-pr a i{display:block}\n'
                '#tjpr-estagio-conteudo .hx-pr a:hover i{background:#b9c9ce}\n'
                '#tjpr-estagio-conteudo .hx-pr a:hover i.on{background:var(--navy)}\n')
def tutoriais(s):
    PAINEL = (r'<div class="abC-p" id="tjpr-estagio-(abertura|movimentacao)-(\d)" data-panel="([am])\d"[^>]*><div class="abC-tx">'
              r'(<span class="hx-pr" aria-hidden="true">((?:<i(?: class=on)?></i>)+)</span>)<p class="abC-k">([^<]*)</p><h[56][^>]*>([^<]*)</h[56]>')
    titulos = {(m.group(1), int(m.group(2))): f'{m.group(6)}: {m.group(7)}' for m in re.finditer(PAINEL, s)}
    assert len(titulos) == 10, len(titulos)
    def painel(m):
        nome, atual, letra, span, tracos = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)
        segs = re.findall(r'<i(?: class=on)?></i>', tracos)
        assert len(segs) == 5
        links = ''.join(f'<a data-tab="{letra}{p}" href="#tjpr-estagio-{nome}-{p}" aria-label="{titulos[nome, p]}" '
                        f'title="{titulos[nome, p]}"' + (' aria-current="step"' if p == atual else '') + f'>{seg}</a>'
                        for p, seg in enumerate(segs, 1))
        return m.group(0).replace(span, f'<span class="hx-pr" role="group" aria-label="Ir para o passo">{links}</span>', 1)
    s, n = re.subn(PAINEL, painel, s)
    assert n == 10, n
    s = troca(s, "R.querySelectorAll('.hxT .etC-pn a[data-tab]')", "R.querySelectorAll('.hxT .etC-pn a[data-tab],.hxT .hx-pr a[data-tab]')")
    k = s.index('</style>', s.index('id="tjpr-estagio-conteudo"'))
    return s[:k] + CSS_TUTORIAL + s[k:]


SVG = ('<svg aria-hidden="true" fill="none" focusable="false" height="{t}" stroke="currentColor" stroke-linecap="round" '
       'stroke-linejoin="round" stroke-width="{w}" viewbox="0 0 24 24" width="{t}" xmlns="http://www.w3.org/2000/svg">'
       '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle>'
       '<path d="m16 11 2 2 4-4"></path></svg>')                     # pessoa com visto: recontratação
ALERTA = ('<svg aria-hidden="true" fill="none" focusable="false" height="20" stroke="currentColor" stroke-linecap="round" '
          'stroke-linejoin="round" stroke-width="1.75" viewbox="0 0 24 24" width="20" xmlns="http://www.w3.org/2000/svg">'
          '<path d="M12 3 2 20h20z"></path><path d="M12 10v4"></path><path d="M12 17h.01"></path></svg>')   # o mesmo do aviso do 1.3
DECRETO = ('<a href="https://www.tjpr.jus.br/legislacao-atos-normativos/-/atos/documento/4620019" rel="noopener" target="_blank">'
           'Decreto Judiciário nº 345/2019<span aria-hidden="true"> ↗</span><span class="sr"> (abre em nova aba)</span></a>')
TOPO_B = ('<p class="topo"><a href="#tjpr-estagio-topo"><svg aria-hidden="true" fill="none" focusable="false" height="16" '
          'stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewbox="0 0 24 24" width="16" '
          'xmlns="http://www.w3.org/2000/svg"><path d="M12 19V5"></path><path d="m6 11 6-6 6 6"></path></svg>Voltar ao topo</a></p>\n')
CSS_RECONTRATACAO = ('#tjpr-estagio-conteudo .apR-ops.rcR-passos{grid-template-columns:minmax(0,1fr)}\n'
                     # rótulo no teal do 1.3: o --ci da etapa 3 (mint-i, #1d8a78) dá 4,23:1 no branco, abaixo de 4,5:1 para 12 px
                     '#tjpr-estagio-conteudo .rcR-passos li::before{content:"Passo " counter(op);color:var(--teal-i)}\n')

def recontratacao(s, v):
    bloco = (
        '<div class="sb" id="tjpr-estagio-recontratacao">\n'
        f'<div class="sbh" data-bx-keep=""><span aria-hidden="true"><i class="sbn">3.2</i>{SVG.format(t=20, w=1.75)}</span>'
        '<div><h4>Recontratação de estagiários</h4><p>Para continuar o estágio depois da mudança de curso ou de instituição de ensino.</p></div></div>\n'
        '<div class="apR rcR" data-pub="est unid">\n'
        '<div class="apR-in" data-u=""><p>Diante da alteração de curso e/ou de instituição de ensino, a renovação do termo de compromisso não é mais possível.</p>'
        '<p>Para resolver o entrave à continuidade do estágio, foi criada a <strong>recontratação</strong>, com base nos artigos 23, 26, 31 e 36 do '
        f'{DECRETO}. Leia as orientações abaixo.</p></div>\n'
        '<div class="apR-como"><h5>Como solicitar a recontratação:</h5>'
        '<ol class="apR-ops rcR-passos">'
        '<li data-u="">Encaminhar requerimento, via protocolo SEI, para a <strong>SG-SGP-CDHO-DGERV</strong>, solicitando a recontratação. '
        'O expediente deve conter o arquivo PDF da <strong>declaração de matrícula</strong> do novo curso e/ou da nova instituição de ensino.</li>'
        '<li data-u="">Aguardar o deferimento do pedido no protocolo SEI.</li>'
        '<li data-u="">O estudante deve reunir toda a <a href="#tjpr-estagio-documentacao">documentação de uma nova admissão</a>, '
        '<strong>atualizada</strong> (emitida há no máximo 30 dias).</li>'
        '<li data-u="">Com o pedido deferido no SEI e os documentos da admissão atualizados, <strong>rescindir o termo de compromisso</strong> '
        'ou, se houver tarefa de renovação aberta, pedir o cancelamento dela para então rescindir.</li>'
        '<li data-u="">Com o termo de compromisso efetivamente rescindido, a Divisão de Estágio poderá iniciar a tarefa de '
        '<strong>Admissão (Recontratação)</strong>, para que a unidade de estágio dê continuidade à admissão.</li>'
        '</ol></div>\n'
        '<p class="apR-regra" data-u=""><strong>A data de efeito da rescisão define quando a tarefa de recontratação pode ser aberta.</strong> '
        'Por exemplo: se a rescisão tiver efeito em 15/5, a tarefa de recontratação só poderá ser gerada a partir de 16/5.</p>\n'
        f'<div class="apR-warn" role="note" data-u=""><span aria-hidden="true">{ALERTA}</span><div><p class="lbl">Importante</p>'
        '<h5>Entre a rescisão e o início do novo contrato, o estagiário deve se afastar das atividades.</h5>'
        '<p>Esses dias não geram pagamento de bolsa-auxílio nem de auxílio-transporte.</p></div></div>\n'
        '</div>\n'
        + (TOPO_B if v == 'B' else '') +
        '</div>\n')
    s = troca(s, '<div class="sb" id="tjpr-estagio-movimentacoes">\n<div class="sbh" data-bx-keep=""><span aria-hidden="true"><i class="sbn">3.2</i>',
                 bloco + '<div class="sb" id="tjpr-estagio-movimentacoes">\n<div class="sbh" data-bx-keep=""><span aria-hidden="true"><i class="sbn">3.3</i>')
    # roteiros: logo depois de "Renovação…"
    item = '<li><a href="#tjpr-estagio-recontratacao">Recontratação</a></li>'
    s = troca(s, '<li><a href="#tjpr-estagio-dd-renovacao">Renovação e desligamento</a></li>',
                 '<li><a href="#tjpr-estagio-dd-renovacao">Renovação e desligamento</a></li>' + item)
    s = troca(s, '<li><a href="#tjpr-estagio-dd-renovacao">Renovação e mudança de curso</a></li>',
                 '<li><a href="#tjpr-estagio-dd-renovacao">Renovação e mudança de curso</a></li>' + item)
    # quem chega pela mudança de curso: tema "Renovação e mudança de curso" (padrão "Veja o tema …") e FAQ 31, cuja última
    # frase citava entre aspas uma orientação que não existe na página; agora aponta para o novo bloco
    link = '<a href="#tjpr-estagio-recontratacao">Recontratação de estagiários</a>'
    s = troca(s, 'e o novo termo pode começar em até 45 dias. <span class="ref">(art. 36, §§ 3º e 4º)</span>',
                 f'e o novo termo pode começar em até 45 dias. Veja o passo a passo em {link}. <span class="ref">(art. 36, §§ 3º e 4º)</span>')
    s = troca(s, '<p>Dúvidas como proceder em caso de alteração de curso e/ou de instituição de ensino: "Alteração de Curso e/ou '
                 'Instituição de Ensino e Impossibilidade de Renovação do Termo de Compromisso".</p>',
                 f'<p>Para saber como proceder em caso de alteração de curso e/ou de instituição de ensino, veja {link}.</p>')
    s = troca(s, 'Rotina, remanejamento e permuta', 'Rotina, recontratação, remanejamento e permuta')
    s = troca(s, '(1.2 e 3.2)', '(1.2 e 3.3)')
    if v == 'A':                                   # menu lateral: subseções de "Durante o estágio"
        s = troca(s, '<li><a href="#tjpr-estagio-movimentacoes" tabindex="-1">',
                     f'<li><a href="#tjpr-estagio-recontratacao" tabindex="-1"><span class="lb">Recontratação</span>'
                     f'<span class="ic">{SVG.format(t=16, w=2)}</span></a></li><li><a href="#tjpr-estagio-movimentacoes" tabindex="-1">')
    k = s.index('</style>', s.index('id="tjpr-estagio-conteudo"'))
    return s[:k] + CSS_RECONTRATACAO + s[k:]


def css_conteudo(s):
    """(início, fim) do <style> do conteúdo: o primeiro depois do contêiner (nas prévias, o primeiro <style> é o da moldura)."""
    a = s.index('<style', s.index('id="tjpr-estagio-conteudo"'))
    return s.index('>', a) + 1, s.index('</style>', a)


publicar = {}
for v in 'AB':
    for pref in ('', 'previa-', 'render-'):
        s = (R2 / f'{pref}estagiario-release2-{v}.html').read_text(encoding='utf-8')
        s = recontratacao(tutoriais(barra(release3(s))), v)
        # 4. Prévias e render com o CSS do arquivo de publicação. O build da release 1 aplicou as trocas de CSS de "aovivo"
        #    (.qr-c button → [data-src], quadro da bolsa em lista) só no primeiro <style>, que nas prévias é o da moldura:
        #    lá o "Quem resolve?" aparecia sem os botões e a bolsa sem a grade. O arquivo de publicação nunca teve o problema.
        if pref:
            a, b = css_conteudo(s); pa, pb = css_conteudo(publicar[v])
            s = s[:a] + publicar[v][pa:pb] + s[b:]
        else:
            publicar[v] = s
        assert s.count(f' r2 r2-{v.lower()}"') == 1
        s = s.replace(f' r2 r2-{v.lower()}"', f' r2 r2-{v.lower()} r3 r3-{v.lower()}"')
        s = s.replace(f'estagiario-release2-{v}', f'estagiario-release3-{v}')
        with open(D / f'{pref}estagiario-release3-{v}.html', 'w', encoding='utf-8', newline='\n') as f:
            f.write(s)
print('ok')
