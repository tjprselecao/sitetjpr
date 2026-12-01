"""build-release4.py → release 4, propostas A e B, a partir de current/current.html (modelo sem menu flutuante).

Nesta release, A e B NÃO são "com/sem flutuante": são duas propostas de diagramação dos itens novos, para comparar.
Conteúdo idêntico nas duas.

Comum às duas
0. Bloco temporário do recesso (fora da navegação): emojis ocultos ao leitor de tela (span aria-hidden), título em
   caixa normal exibido em maiúsculas via CSS, texto das datas ("a partir de 04/12").
1. Novo 2.4 "Checklist de ambientação" (depois de 2.3), com as 6 listas do PDF; caixas só visuais (CSS, sem input).
   A rotina semanal e o acompanhamento diário do PDF não entram (são formulários). Itens do Seu roteiro atualizados.
2. Crachá (3.1 · Seguro e crachá): passo a passo "Como solicitar o seu crachá" + link direto do SIGA; FAQ 12 aponta para ele.
3. Ponto Eletrônico: nova sanfona logo abaixo de "Frequência, faltas e atestados" (estagiários e unidades).

Proposta A · linha do tempo: checklist em 6 sanfonas numeradas (as 2 primeiras abertas); crachá e ponto em passos numerados.
Proposta B · primeiro dia em destaque: "Antes de começar" e "Primeiro dia" em cartões sempre visíveis + 4 sanfonas;
              crachá e ponto em formato compacto (caminho + botão), mais próximo do texto original.
Regras: sem elemento inline vazio (o CMS apaga <em> vazio), tamanhos com calc(Npx*var(--z,1)), links externos com
↗ + "(abre em nova aba)", caminhos de menu como lista (o leitor anuncia "lista, 3 itens"; a seta é só visual).
"""
import pathlib, re
D = pathlib.Path(__file__).parent
CUR = D.parent / 'current' / 'current.html'
NOVA = ' rel="noopener" target="_blank"'
FIM = '<span aria-hidden="true"> ↗</span><span class="sr"> (abre em nova aba)</span>'
SIGA_CRACHA = 'https://siga.tjpr.jus.br/assystnet/application.jsp#serviceOfferings/733'


def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


def svg(w, sw, corpo):
    return (f'<svg aria-hidden="true" fill="none" focusable="false" height="{w}" stroke="currentColor" stroke-linecap="round" '
            f'stroke-linejoin="round" stroke-width="{sw}" viewbox="0 0 24 24" width="{w}" xmlns="http://www.w3.org/2000/svg">{corpo}</svg>')


IC_LISTA = svg(20, 1.75, '<path d="M10 6h10"></path><path d="M10 12h10"></path><path d="M10 18h10"></path><path d="m3 6 1.5 1.5L7 5"></path><path d="m3 12 1.5 1.5L7 11"></path><path d="m3 18 1.5 1.5L7 17"></path>')
IC_RELOGIO = svg(20, 1.75, '<circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path>')
IC_LAMPADA = svg(16, 2, '<path d="M9 18h6"></path><path d="M10 21h4"></path><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"></path>')
IC_TELA = svg(16, 2, '<rect height="12" rx="2" width="18" x="3" y="4"></rect><path d="M8 20h8M12 16v4"></path>')


def rota(rotulo, passos):
    lis = ''.join(f'<li>{p}</li>' for p in passos)
    return f'<ol aria-label="{rotulo}" class="rota">{lis}</ol>'


def dica(txt):
    return f'<p class="dica">{IC_LAMPADA}<span><b>Dica:</b> {txt}</span></p>'


# ---------------------------------------------------------------- 0. recesso
def recesso(s):
    s = troca(s, '>RECESSO DE FIM DE ANO 2026</h3>', '>Recesso de fim de ano 2026</h3>')
    for e in ('📅', '🚫', '💰'):
        s = troca(s, f'<strong>{e} ', f'<strong><span aria-hidden="true">{e}</span> ')
    s = troca(s, 'Os requerimentos de pedido poderão ser efetuados <strong>até o dia 03/12</strong>. Requerimentos com início posterior a 04/12 serão indeferidos.',
                 'Os requerimentos poderão ser efetuados <strong>até o dia 03/12</strong>. Requerimentos com início a partir de 04/12 serão indeferidos.')
    return s


# ---------------------------------------------------------------- 1. checklist
EJUD = f'<a href="https://ejud.tjpr.jus.br"{NOVA}>cursos iniciais da EJUD{FIM}</a>'
FASES = [  # (título, subtítulo do PDF, itens)
    ('Antes de começar', '', [
        'Confirmar a data de início e o local de apresentação, observada a vigência do termo de compromisso de estágio.',
        'Identificar o nome e o contato do supervisor ou da pessoa que fará a recepção.',
        'Conferir o horário do estágio e a compatibilidade com as atividades acadêmicas.',
        'Verificar com a unidade se é necessário providenciar alguma informação para acesso às instalações.']),
    ('Primeiro dia', 'Conhecer pessoas, espaços e orientações', [
        'Apresentar-me ao supervisor, à chefia e à equipe; saber a quem recorrer quando o supervisor não estiver disponível.',
        'Conhecer o ambiente de trabalho: posto de atividades, banheiros, copa, acessibilidade, saídas de emergência e orientações de segurança.',
        'Entender o que a unidade faz e como minhas atividades contribuem para o atendimento e o funcionamento do TJPR.',
        'Confirmar horários de entrada, saída e intervalo, bem como o procedimento de <a href="#tjpr-estagio-dd-frequencia">registro da frequência</a>.',
        'Verificar os acessos institucionais necessários (conta, e-mail e sistemas), sem compartilhar senhas.',
        'Solicitar o crachá funcional pelo SIGA, conforme orientações da unidade. Veja <a href="#tjpr-estagio-cracha">como solicitar o crachá</a>.',
        'Identificar os canais de contato da unidade e de suporte técnico, quando necessários.',
        'Receber orientações iniciais sobre postura profissional, atendimento respeitoso, sigilo e proteção de dados.',
        'Saber quais serão minhas primeiras atividades e como pedir ajuda em caso de dúvida.']),
    ('Primeira semana', 'Aprender a rotina', [
        'Conhecer, com o supervisor, as atividades permitidas e os limites de minha atuação como estagiário.',
        'Observar a execução das tarefas com um integrante da equipe antes de realizá-las de forma acompanhada.',
        'Conhecer os sistemas efetivamente utilizados pela unidade (por exemplo, SEI, Projudi ou eproc, quando aplicáveis) e suas regras de acesso.',
        'Aprender os procedimentos de organização de documentos, comunicação institucional e guarda de informações.',
        'Ler as orientações institucionais pertinentes, inclusive as relativas à ética, ao sigilo e à segurança da informação.',
        f'Fazer a matrícula nos {EJUD}.',
        'Alinhar com o supervisor como serão dadas orientações, correções e devolutivas sobre as atividades.']),
    ('Primeiro mês', 'Acompanhar a aprendizagem', [
        'Executar atividades compatíveis com minha formação, com orientação e revisão quando necessárias.',
        'Conhecer as prioridades e os prazos usuais da unidade, sem assumir atribuições privativas de servidores ou magistrados.',
        'Conversar com o supervisor sobre o que aprendi, as dificuldades encontradas e as próximas atividades.',
        'Verificar se os acessos, equipamentos e orientações são suficientes para o desenvolvimento do estágio.',
        'Compreender como informar ausências, atrasos, compromissos acadêmicos e eventuais alterações de dados pessoais ou acadêmicos.',
        'Definir um momento de acompanhamento periódico com o supervisor.']),
    ('Ao longo do estágio', 'Informações importantes', [
        'Manter meus dados e minha situação acadêmica atualizados pelos canais indicados pelo TJPR.',
        'Comunicar antecipadamente períodos de avaliações acadêmicas e apresentar a documentação exigida para eventual <a href="#tjpr-estagio-dd-jornada">redução da jornada</a>.',
        'Conhecer as <a href="#tjpr-estagio-rotina">regras aplicáveis</a> à frequência, à bolsa-auxílio, ao auxílio-transporte, ao recesso e ao encerramento do estágio.',
        'Informar ao supervisor situações de dificuldade, tratamento inadequado ou necessidades de acessibilidade, buscando também os canais institucionais pertinentes.',
        'Participar, quando disponíveis e pertinentes, de atividades formativas relacionadas ao estágio.']),
    ('Para conversar com o supervisor', '', [
        'Quais atividades devo priorizar nesta semana?',
        'Que decisões ou documentos precisam de revisão antes de seguir?',
        'Como devo proceder quando não souber realizar uma tarefa?',
        'Como e quando receberei orientações sobre meu desenvolvimento?']),
]
ATENCAO = ('<p class="ck-at"><b>Atenção:</b> a redução da jornada durante períodos de avaliações acadêmicas depende das condições e da '
           'comprovação previstas na regulamentação vigente. Combine a comunicação com antecedência com o supervisor.</p>')
INTRO = ('<p class="ck-in">Use este roteiro para acompanhar o início do estágio. Realize os itens conforme as atividades da unidade e as '
         'orientações do supervisor. Nem todos os sistemas e procedimentos se aplicam a todos os estágios.</p>')


def lista(itens):
    return '<ul class="ck">\n' + ''.join(f'\t<li>{t}</li>\n' for t in itens) + '</ul>'


def resumo(sub, itens, k):
    n = f'{len(itens)} {"perguntas" if k == 5 else "itens"}'
    return f'{sub} · {n}' if sub else n


def corpo_fase(k, itens):
    return lista(itens) + ('\n' + ATENCAO if k == 5 else '')


def checklist_A():
    out = ['<div class="ckA">']
    for k, (tit, sub, itens) in enumerate(FASES):
        aberto = ' open=""' if k < 2 else ''
        out.append(f'<details class="ckA-f" data-u=""{aberto}><summary><span aria-hidden="true" class="ckA-n">{k + 1}</span>'
                   f'<span class="ckA-t"><b>{tit}</b><small>{resumo(sub, itens, k)}</small></span></summary>\n'
                   f'<div class="ckA-b">\n{corpo_fase(k, itens)}\n</div>\n</details>')
    out.append('</div>')
    return '\n'.join(out)


def checklist_B():
    rot = ['Antes', 'Dia 1']
    out = ['<div class="ckB-top">']
    for k in (0, 1):
        tit, sub, itens = FASES[k]
        out.append(f'<div class="ckB-c{" d1" if k else ""}" data-u="">\n<p class="ckB-k">{rot[k]}</p>\n<h5>{tit}</h5>\n'
                   + (f'<p class="ckB-s">{sub}</p>\n' if sub else '') + lista(itens) + '\n</div>')
    out.append('</div>\n<p class="dd-sub ckB-m">Depois do primeiro dia</p>\n<div class="ckB-l">')
    for k in range(2, 6):
        tit, sub, itens = FASES[k]
        out.append(f'<details class="ckB-f" data-u=""><summary><span class="ckB-t"><b>{tit}</b><small>{resumo(sub, itens, k)}</small></span></summary>\n'
                   f'<div class="ckB-b">\n{corpo_fase(k, itens)}\n</div>\n</details>')
    out.append('</div>')
    return '\n'.join(out)


def checklist(s, v, topo):
    bloco = ('<div class="sb" id="tjpr-estagio-checklist">\n'
             f'<div class="sbh" data-bx-keep=""><span aria-hidden="true"><i class="sbn">2.4</i>{IC_LISTA}</span>\n\n<div>\n'
             '<h4>Checklist de ambientação</h4>\n\n<p>Um roteiro para acompanhar a recepção e os primeiros meses do estágio.</p>\n</div>\n</div>\n\n'
             f'<div class="ck-w" data-pub="cand unid est">\n{INTRO}\n{checklist_A() if v == "A" else checklist_B()}\n</div>\n\n'
             f'{topo}\n</div>\n\n')
    i = s.index('id="tjpr-estagio-primeiro-dia"')
    j = s.index('<div class="extra one">', i)
    s = s[:j] + bloco + s[j:]
    # Seu roteiro
    s = troca(s, '<li><a href="#tjpr-estagio-primeiro-dia">Antes do primeiro dia</a></li>',
                 '<li><a href="#tjpr-estagio-primeiro-dia">Antes do primeiro dia</a></li>\n\t<li><a href="#tjpr-estagio-checklist">Checklist de ambientação</a></li>', 2)
    s = troca(s, '<ol class="rt">\n\t<li><a href="#tjpr-estagio-dd-bolsa">',
                 '<ol class="rt">\n\t<li><a href="#tjpr-estagio-checklist">Checklist de ambientação</a></li>\n\t<li><a href="#tjpr-estagio-dd-bolsa">')
    return s


# ---------------------------------------------------------------- 2. crachá
CR_INTRO = ('O <strong>crachá funcional</strong> identifica o estagiário e permite o acesso às dependências do TJPR. '
            'A solicitação é feita pelo <strong>SIGA</strong>.')
CR_ROTA = rota('Caminho no SIGA', ['Serviços', 'Gestão de Pessoas (SEGEP)', 'Crachá Funcional'])
CR_BTN = f'<a class="btn" href="{SIGA_CRACHA}"{NOVA}>{IC_TELA}Solicitar Crachá Funcional{FIM}</a>'
CR_DICA = dica('caso o link direto não funcione, entre normalmente no SIGA e siga o caminho indicado acima.')


def cracha(s, v):
    if v == 'A':
        miolo = (f'<p>{CR_INTRO}</p>\n<ol class="pass">\n'
                 f'\t<li><b>Abra o pedido no SIGA</b><p>No SIGA, acesse:</p>{CR_ROTA}<p>{CR_BTN}</p></li>\n'
                 '\t<li><b>Preencha e envie</b><p>Faça login com suas credenciais institucionais, preencha os dados solicitados e envie o pedido.</p></li>\n'
                 '\t<li><b>Acompanhe</b><p>O andamento poderá ser acompanhado pelo próprio SIGA.</p></li>\n</ol>\n' + CR_DICA)
    else:
        miolo = (f'<p>{CR_INTRO}</p>\n<p class="rota-k">No SIGA, acesse:</p>\n{CR_ROTA}\n<p>{CR_BTN}</p>\n'
                 '<p>Faça login com suas credenciais institucionais, preencha os dados solicitados e envie o pedido. '
                 'Depois, o andamento poderá ser acompanhado pelo próprio SIGA.</p>\n' + CR_DICA)
    bloco = (f'<div class="cr cr-{v.lower()}" data-u="" id="tjpr-estagio-cracha">\n<h4>Como solicitar o seu crachá</h4>\n\n'
             f'<div class="t">\n{miolo}\n</div>\n</div>\n\n')
    s = troca(s, '<div class="ddc">\n<h4>Crachás</h4>', bloco + '<div class="ddc">\n<h4>Crachás</h4>')
    s = troca(s, '<small>Cobertura contra acidentes e identificação.</small>',
                 '<small>Cobertura contra acidentes, identificação e como pedir o crachá.</small>')
    s = troca(s, 'através do e-mail cracha@tjpr.jus.br .</p>',
                 'através do e-mail cracha@tjpr.jus.br .</p>\n\n<p>Para pedir o crachá pelo SIGA, veja o passo a passo em '
                 '<a href="#tjpr-estagio-cracha">Como solicitar o seu crachá</a>.</p>')
    return s


# ---------------------------------------------------------------- 3. ponto eletrônico
PT_LEAD = ('<strong>Recomendamos a utilização do Ponto Eletrônico para o acompanhamento da frequência dos estagiários.</strong> '
           'Embora seu uso não seja obrigatório, a ferramenta facilita o controle dos horários de entrada e saída e auxilia no '
           'preenchimento do boletim de frequência, especialmente nos casos em que o estágio envolve <strong>teletrabalho parcial</strong>.')
PT_R1 = rota('Caminho no SIGA', ['Serviços', 'Sistemas Institucionais', 'Ponto', 'Gerenciar acesso'])
PT_R2 = rota('Caminho no Ponto Eletrônico', ['Administração', 'Servidores'])
PT_P2A = '<p>Após a concessão do acesso, entre no <strong>Ponto Eletrônico</strong> e acesse:</p>'
PT_P2B = '<p>Em <strong>Adicionar Servidor</strong>, informe a <strong>sigla do estagiário</strong> para incluí-lo no acompanhamento da unidade.</p>'
PT_DICA = dica('esse procedimento pode ser realizado pelo próprio servidor após a concessão do acesso, facilitando a gestão da '
               'frequência dos estagiários sob sua supervisão.')


def ponto(s, v):
    i = s.index('id="tjpr-estagio-dd-frequencia"')
    i = s.rfind('<details', 0, i)
    j = s.index('</summary>', i) + len('</summary>')
    summ = s[i:j]
    summ = re.sub(r'<summary><span aria-hidden="true"><svg.*?</svg></span>', f'<summary><span aria-hidden="true">{IC_RELOGIO}</span>', summ, count=1, flags=re.S)
    for a, b in [('class="ddq gold"', 'class="ddq teal"'), ('id="tjpr-estagio-dd-frequencia"', 'id="tjpr-estagio-dd-ponto"'),
                 ('<b>Frequência, faltas e atestados</b>', '<b>Ponto Eletrônico</b>'),
                 ('<small>Como faltas, atrasos e atestados afetam a bolsa.</small>', '<small>Recomendado para acompanhar a frequência dos estagiários.</small>'),
                 ('<i>Ver regras</i>', '<i>Ver passo a passo</i>')]:
        summ = troca(summ, a, b)
    if v == 'A':
        passos = ('<ol class="pass">\n'
                  f'\t<li><b>Solicite o acesso</b><p>No SIGA, acesse:</p>{PT_R1}</li>\n'
                  f'\t<li><b>Inclua os estagiários</b>{PT_P2A}{PT_R2}{PT_P2B}</li>\n</ol>')
    else:
        passos = (f'<p class="dd-sub">1 · Solicite o acesso</p>\n<p>No SIGA, acesse:</p>\n{PT_R1}\n\n'
                  f'<p class="dd-sub">2 · Inclua os estagiários</p>\n{PT_P2A}\n{PT_R2}\n{PT_P2B}')
    bloco = (f'\n\n{summ}\n\n<div class="ddq-b pt pt-{v.lower()}">\n<p class="dd-lead">{PT_LEAD}</p>\n\n{passos}\n\n{PT_DICA}\n</div>\n</details>')
    k = s.index('</details>', j) + len('</details>')
    s = s[:k] + bloco + s[k:]
    s = troca(s, '<li><a href="#tjpr-estagio-dd-frequencia">Frequência e boletim</a></li>',
                 '<li><a href="#tjpr-estagio-dd-frequencia">Frequência e boletim</a></li>\n\t<li><a href="#tjpr-estagio-dd-ponto">Ponto Eletrônico</a></li>')
    s = troca(s, '<li><a href="#tjpr-estagio-dd-frequencia">Frequência e atestados</a></li>',
                 '<li><a href="#tjpr-estagio-dd-frequencia">Frequência e atestados</a></li>\n\t<li><a href="#tjpr-estagio-dd-ponto">Ponto Eletrônico</a></li>')
    return s


# ---------------------------------------------------------------- CSS
C = '#tjpr-estagio-conteudo '
def z(px): return f'calc({px}px*var(--z,1))'
CSS_COMUM = f'''/* [r4] recesso (temporário): título em maiúsculas só no visual */
{C}#tjpr-estagio-recesso .h4{{text-transform:uppercase}}
/* [r4] 2.4 checklist: caixas só visuais */
{C}.ck-in{{margin:0 0 4px;color:var(--txt);font-size:{z(16)};line-height:1.7}}
{C}.ck{{margin:0;padding:0;list-style:none}}
{C}.ck li{{position:relative;margin:0;padding:0 0 0 28px;color:var(--txt);font-size:{z(14)};line-height:1.65}}
{C}.ck li+li{{margin-top:8px}}
{C}.ck li::before{{content:"";position:absolute;left:0;top:.22em;width:13px;height:13px;border:1.5px solid #8a6a1f;border-radius:3px;background:#fff}}
{C}.ck-at{{margin:16px 0 0;padding:12px 16px;border-radius:8px;background:var(--paper);color:var(--txt);font-size:{z(14)};line-height:1.65}}
/* [r4] caminho de menu (SIGA, Ponto): lista; a seta é só visual */
{C}.rota{{display:flex;flex-wrap:wrap;gap:8px 26px;margin:4px 0 12px;padding:0;list-style:none}}
{C}.rota li{{position:relative;margin:0;padding:4px 12px;border:1px solid #c9d8dc;border-radius:999px;background:#fff;color:var(--navy);font-size:{z(14)};font-weight:700;line-height:1.45}}
{C}.rota li+li::before{{content:"→";content:"→"/"";position:absolute;left:-20px;top:50%;transform:translateY(-50%);color:var(--teal-i);font-weight:700}}
{C}.rota-k{{margin:12px 0 0;font-weight:700;color:var(--navy)}}
{C}.dica{{display:flex;gap:8px;margin:16px 0 0;padding:12px 16px;border-left:3px solid var(--gold);background:#fdf5e1;color:var(--txt);font-size:{z(14)};line-height:1.65}}
{C}.dica>svg{{flex:0 0 auto;margin-top:3px;color:#8a6a1f}}
{C}.dica b{{color:var(--goldtxt)}}
{C}.cr{{margin:20px 0 0;padding:16px 16px;border-radius:12px;background:var(--paper)}}
{C}.cr>h4{{margin:0 0 8px;color:var(--navy);font-size:{z(16)};line-height:1.4}}
{C}.cr .t{{color:var(--txt);font-size:{z(14)};line-height:1.65}}
{C}.cr .t>p{{margin:0 0 8px}}
{C}.cr .btn{{margin:0}}
{C}.pt>p:not(.dd-lead):not(.dd-sub){{margin:0 0 6px;font-size:{z(14)};line-height:1.7}}
'''
CSS_PASS = f'''/* [r4] passos numerados (proposta A) */
{C}.pass{{display:grid;gap:16px;margin:16px 0 0;padding:0;list-style:none;counter-reset:ps}}
{C}.pass>li{{position:relative;margin:0;padding:0 0 0 44px;counter-increment:ps;font-size:{z(14)};line-height:1.65}}
{C}.pass>li::before{{content:counter(ps);position:absolute;left:0;top:0;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--teal-i);color:#fff;font-size:{z(14)};font-weight:700}}
{C}.pass>li:not(:last-child)::after{{content:"";position:absolute;left:14px;top:36px;bottom:-12px;width:2px;background:#c9d8dc}}
{C}.pass>li>b{{display:block;margin:4px 0 4px;color:var(--navy);font-size:{z(16)}}}
{C}.pass>li>p{{margin:0 0 6px}}
{C}.pass .btn{{margin:4px 0 0}}
'''
SUMM = lambda p: f'''{C}.{p}>summary{{display:flex;align-items:center;gap:12px;min-height:44px;cursor:pointer;list-style:none}}
{C}.{p}>summary::-webkit-details-marker{{display:none}}
{C}.{p}>summary::after{{content:"";flex:0 0 auto;width:8px;height:8px;margin:0 6px 0 auto;border-right:2px solid var(--teal-i);border-bottom:2px solid var(--teal-i);transform:rotate(45deg)}}
{C}.{p}[open]>summary::after{{transform:rotate(-135deg)}}
{C}.{p}>summary b{{display:block;color:var(--navy);font-size:{z(16)};line-height:1.4}}
{C}.{p}>summary small{{display:block;color:var(--muted);font-size:{z(14)};line-height:1.5}}
{C}.{p}>summary:hover b{{text-decoration:underline}}
'''
CSS_A = CSS_PASS + f'''/* [r4] 2.4 proposta A: linha do tempo em sanfonas */
{C}.ckA{{margin:16px 0 0}}
{C}.ckA-f{{position:relative;margin:0;padding:0 0 0 48px}}
{C}.ckA-f:not(:last-child)::before{{content:"";position:absolute;left:16px;top:44px;bottom:0;width:2px;background:#c9d8dc}}
{C}.ckA-f>summary{{padding:6px 0}}
{C}.ckA-n{{position:absolute;left:0;top:6px;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--teal-t);color:var(--teal-i);font-size:{z(14)};font-weight:700}}
{C}.ckA-f[open] .ckA-n{{background:var(--teal-i);color:#fff}}
{C}.ckA-b{{padding:8px 0 24px}}
''' + SUMM('ckA-f')
CSS_B = f'''/* [r4] 2.4 proposta B: primeiro dia em destaque + sanfonas */
{C}.ckB-top{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:16px 0 0;align-items:start}}
{C}.ckB-c{{padding:20px 24px;border-left:4px solid var(--teal);border-radius:4px 16px 16px 4px;background:var(--paper)}}
{C}.ckB-c.d1{{border-color:var(--gold);background:#fdf5e1}}
{C}.ckB-k{{margin:0 0 4px;color:var(--teal-i);font-size:{z(12)};font-weight:700;letter-spacing:.8px;text-transform:uppercase}}
{C}.ckB-c.d1 .ckB-k{{color:var(--goldtxt)}}
{C}.ckB-c h5{{margin:0 0 4px;color:var(--navy);font-size:{z(18)};line-height:1.35}}
{C}.ckB-s{{margin:0 0 12px;color:var(--muted);font-size:{z(14)}}}
{C}.ckB-c h5+.ck{{margin-top:12px}}
{C}.ckB-m{{margin:28px 0 4px}}
{C}.ckB-f{{border-top:1px solid var(--line)}}
{C}.ckB-f:last-child{{border-bottom:1px solid var(--line)}}
{C}.ckB-f>summary{{padding:12px 0}}
{C}.ckB-b{{padding:4px 0 20px}}
@media (max-width:600px){{{C}.ckB-top{{grid-template-columns:minmax(0,1fr)}}{C}.ckB-c{{padding:16px 16px}}}}
''' + SUMM('ckB-f')


def css(s, v):
    a = s.index('<style', s.index('id="tjpr-estagio-conteudo"'))
    b = s.index('</style>', a)
    return s[:b] + CSS_COMUM + (CSS_A if v == 'A' else CSS_B) + s[b:]


base = CUR.read_text(encoding='utf-8')
TOPO = re.search(r'<p class="topo">.*?</p>', base).group(0)
for v in 'AB':
    s = recesso(base)
    s = checklist(s, v, TOPO)
    s = cracha(s, v)
    s = ponto(s, v)
    s = css(s, v)
    s = troca(s, ' r3 r3-b"', f' r3 r3-b r4 r4-{v.lower()}"')
    with open(D / f'estagiario-release4-{v}.html', 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)
print('ok')
