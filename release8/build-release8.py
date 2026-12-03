"""build-release8.py → release 8, versões A e B, a partir da release 7 (A e B, sem outras mudanças).

"Residência jurídica e voluntariado" deixa de ter dois cards lado a lado e passa a ter duas mini-seções (mesmo padrão
.sb/.sbh de "Quem resolve?" e "Legislação"). Pedido do usuário em 01/12/2026: os dois programas não são o foco da página
(terão páginas próprias no futuro), então o conteúdo é MUITO resumido e o peso fica nos links para os guias e documentos.
  · Residência jurídica: norma e atendimento; espaço reservado mantido (conteúdo em elaboração);
  · Serviço voluntário — resumo tirado do "Roteiro de admissão e renovação de voluntário" da SEGEP, com as regras
    confirmadas pelo usuário (até 6 h por dia entre 11h e 20h; documentos emitidos há no máximo 30 dias, assinados
    digitalmente ou de próprio punho; crachá pelo e-mail cracha@tjpr.jus.br):
      "Como funciona" (dois parágrafos em texto corrido) · "Guia e documentos" (roteiro + 6 modelos, com tamanho real em KB); norma, atendimento,
      certidão e crachá numa linha de referência logo abaixo do título (mesma ordem da residência);
  · formulários e roteiro novos (forms/modernos/voluntario-*.pdf), já publicados no portal (URLs em LINKS). Arquivo sem
    URL vira "#pendente-<arquivo>" no CMS e, nas prévias, aponta para a cópia local;
  · ids mantidos (tjpr-estagio-residencia-juridica, tjpr-estagio-voluntariado): menu "Nesta página", links internos e
    destaque por perfil ("res") continuam funcionando sem mudança;
  · nada de elemento vazio (o CMS apaga), nada de script novo.
Só a versão A é gerada (o usuário descartou a B em 01/12/2026).
Correção feita à mão pelo usuário no arquivo A e trazida para cá: telefone do atendimento às instituições de ensino
(41) 3228-5703 → (41) 3228-5973 (o da Divisão de Seleção não muda).
"""
import pathlib, re
D = pathlib.Path(__file__).parent
R7 = D.parent / 'release7'
FORMS = D.parent / 'forms' / 'modernos'
P = '#tjpr-estagio-conteudo.r8.r8.r8'
Z = lambda px: f'calc({px}px*var(--z,1))'
SH = '0 .2rem .8rem rgba(23,40,52,.12)'
LN = '#e1e8eb'
FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;1,400&amp;'
          'family=Open+Sans:wght@600;700&amp;display=swap" rel="stylesheet">')

# URL de cada PDF no portal (publicados em 01/12/2026; conferidos byte a byte com forms/modernos/). None = pendente
LINKS = {
    'voluntario-roteiro-admissao-renovacao.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-roteiro-admissao-renovacao',
    'voluntario-requerimento-servico-voluntario.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-requerimento-servico-voluntario',
    'voluntario-termo-adesao.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-termo-adesao',
    'voluntario-declaracao-vinculo-orgao-publico.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-declaracao-vinculo-orgao-publico',
    'voluntario-declaracao-academicos-bachareis.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-declaracao-academicos-bachareis',
    'voluntario-declaracao-licenciamento-oab.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-declaracao-licenciamento-oab',
    'voluntario-declaracao-nepotismo.pdf': 'https://www.tjpr.jus.br/documents/d/departamento-administrativo/voluntario-declaracao-nepotismo',
}


def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90])
    return s.replace(a, b)


def svg(w, corpo, sw=2):
    return (f'<svg aria-hidden="true" fill="none" focusable="false" height="{w}" stroke="currentColor" stroke-linecap="round" '
            f'stroke-linejoin="round" stroke-width="{sw}" viewbox="0 0 24 24" width="{w}" xmlns="http://www.w3.org/2000/svg">{corpo}</svg>')


DOC = svg(16, '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"></path><path d="M14 3v5h5M9 13h6M9 17h4"></path>')
GUIA = svg(16, '<path d="M2 5h7a3 3 0 0 1 3 3v12a2.5 2.5 0 0 0-2.5-2.5H2z"></path><path d="M22 5h-7a3 3 0 0 0-3 3v12a2.5 2.5 0 0 1 2.5-2.5H22z"></path>')
IC_RES = svg(20, '<path d="M2 5h7a3 3 0 0 1 3 3v12a2.5 2.5 0 0 0-2.5-2.5H2z"></path><path d="M22 5h-7a3 3 0 0 0-3 3v12a2.5 2.5 0 0 1 2.5-2.5H22z"></path>', 1.75)
IC_VOL = svg(20, '<path d="M11 14h2a2 2 0 0 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 16"></path><path d="m7 20 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 '
                 '2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.8-2.8L14.4 13"></path><path d="m2 15 6 6"></path><path d="M19.5 8.5c.7-.7 1.5-1.6 '
                 '1.5-2.7A2.7 2.7 0 0 0 16 4a2.7 2.7 0 0 0-5 1.8c0 1.2.8 2 1.5 2.8L16 12z"></path>', 1.75)
EXT = '<span aria-hidden="true"> ↗</span><span class="sr"> (abre em nova aba)</span>'


def ext(url, texto):
    return f'<a href="{url}" rel="noopener" target="_blank">{texto}{EXT}</a>'


def pdf(arq, nome, ic=DOC, extra=''):
    href = LINKS[arq] or f'#pendente-{arq}'
    kb = round((FORMS / arq).stat().st_size / 1024)
    return (f'\t<li>{ic}<a href="{href}" rel="noopener" target="_blank">{nome} <span class="fmt">(PDF, {kb} KB)</span>{EXT}</a>'
            f'{extra}</li>')


def cabeca(ic, titulo, sub):
    return (f'<div class="sbh" data-bx-keep=""><span aria-hidden="true">{ic}</span>\n<div>\n<h4>{titulo}</h4>\n<p>{sub}</p>\n</div>\n</div>')


def ref(*pares):
    return '<dl class="r8m">\n' + '\n'.join(f'\t<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in pares) + '\n</dl>'


def residencia(ph):
    return ('<div class="sb r8s" data-pub="res" data-u="" id="tjpr-estagio-residencia-juridica">\n' +
            cabeca(IC_RES, 'Residência jurídica', 'Programa de residência jurídica do Tribunal de Justiça do Paraná.') + '\n' +
            ref(('Norma', ext('https://www.tjpr.jus.br/legislacao-atos-normativos/-/atos/documento/4743807',
                              'Decreto Judiciário nº 410/2025')),
                ('Atendimento', 'Balcão virtual da Seção de Residência Jurídica. <a href="#tjpr-estagio-balcao-residencia">Ver canal'
                                '<span class="sr"> da residência jurídica</span></a>')) + '\n' + ph + '\n</div>\n')


def voluntariado():
    basico = '\n'.join([
        '<p class="r8t">Podem prestar serviço voluntário pessoas com 18 anos completos que estejam cursando graduação ou '
        'pós-graduação, ou que já tenham concluído a graduação. A jornada é de até 6 horas por dia, sempre entre 11h e 20h, '
        'por um período de até um ano, que pode ser prorrogado até completar dois anos.</p>',
        '<p class="r8t">A admissão não depende de vaga aberta e cada unidade decide quantos voluntários quer receber: a chefia '
        'abre a tarefa no Hércules, anexa os documentos e a SEGEP faz a análise. Na renovação o caminho é o mesmo, mas a tarefa '
        'é aberta automaticamente 45 dias antes do fim do período em curso.</p>'])
    docs = '\n'.join([
        '<p class="r8k">Guia passo a passo</p>',
        '<ul class="links">',
        pdf('voluntario-roteiro-admissao-renovacao.pdf', 'Roteiro de admissão e renovação de voluntário', GUIA),
        '</ul>',
        '<p class="r8k">Modelos para preencher e assinar</p>',
        '<ul class="links">',
        pdf('voluntario-requerimento-servico-voluntario.pdf', 'Requerimento para Prestar Serviço Voluntário'),
        pdf('voluntario-termo-adesao.pdf', 'Termo de Adesão de Serviço Voluntário'),
        pdf('voluntario-declaracao-vinculo-orgao-publico.pdf', 'Declaração de Vínculo com Órgão Público'),
        pdf('voluntario-declaracao-academicos-bachareis.pdf', 'Declaração para Acadêmicos e Bacharéis'),
        pdf('voluntario-declaracao-licenciamento-oab.pdf', 'Declaração de Licenciamento da OAB'),
        pdf('voluntario-declaracao-nepotismo.pdf', 'Declaração de Nepotismo'),
        '</ul>',
        '<p class="r8-obs">Também são exigidos o <strong>comprovante de escolaridade</strong> e as <strong>certidões de antecedentes '
        'criminais</strong> da comarca da unidade e da residência. Todos os documentos devem ter sido emitidos há no máximo '
        '30 dias e assinados digitalmente ou de próprio punho.</p>'])
    return ('<div class="sb r8s" data-pub="res unid" data-u="" id="tjpr-estagio-voluntariado">\n' +
            cabeca(IC_VOL, 'Serviço voluntário', 'Atividade sem remuneração em unidades do Tribunal, para estudantes e graduados.') + '\n' +
            ref(('Norma', ext('https://www.tjpr.jus.br/legislacao-atos-normativos/-/atos/documento/4684800',
                              'Decreto Judiciário nº 900/2017')),
                ('Atendimento', '<a href="#tjpr-estagio-balcao-vagas">Balcão de vagas, documentação e voluntariado</a>'),
                ('Certidão', '<a href="#tjpr-estagio-faq-32">Como pedir a certidão de serviço voluntário</a>'),
                ('Crachá', 'Após a admissão, pelo e-mail <a href="mailto:cracha@tjpr.jus.br">cracha@tjpr.jus.br</a>')) + '\n'
            '<div class="r8g">\n<div class="r8c">\n<h5>Como funciona</h5>\n' + basico + '\n</div>\n'
            '<div class="r8c">\n<h5>Guia e documentos</h5>\n' + docs + '\n</div>\n</div>\n</div>\n')


CSS = f'''
/* ===== release 8 · residência e voluntariado em mini-seções ===== */
{P} .r8s:first-of-type{{margin-top:32px}}
{P} .r8s .sbh{{margin-bottom:16px}}
{P} .r8g{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:stretch;margin:20px 0 0}}
{P} .r8c{{padding:20px 24px 24px;background:#fff;border-radius:1px;box-shadow:{SH}}}
{P} .r8c h5{{margin:0 0 12px;font-family:"Open Sans",Arial,Helvetica,sans-serif;font-size:{Z(16)};font-weight:600;line-height:1.35;color:#002a3a}}
{P} .r8k{{margin:16px 0 6px;color:#566970;font-size:{Z(12)};font-weight:700;letter-spacing:1px;line-height:1.4;text-transform:uppercase}}
{P} .r8c h5+.r8k{{margin-top:0}}
{P} .r8c .links{{margin:0}}
{P} .r8c .links li{{font-size:{Z(15)};line-height:1.5}}
{P} .r8t{{margin:0;color:#002a3a;font-size:{Z(15)};line-height:1.7}}
{P} .r8t+.r8t{{margin-top:12px}}
{P} .r8-obs{{margin:16px 0 0;padding:12px 0 0;border-top:1px solid {LN};color:#566970;font-size:{Z(14)};line-height:1.6}}
{P} .r8m{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px 24px;margin:0;padding:0}}
{P} .r8m>div{{margin:0}}
{P} .r8m dt{{margin:0 0 2px;color:#566970;font-size:{Z(12)};font-weight:700;letter-spacing:1px;text-transform:uppercase}}
{P} .r8m dd{{margin:0;color:#002a3a;font-size:{Z(14)};line-height:1.55}}
{P} .r8s .ph{{margin:20px 0 0;min-height:96px}}
@container est (max-width:760px){{
 {P} .r8g{{grid-template-columns:1fr}}
 {P} .r8c{{padding:16px}}
}}
'''


def secao(s):
    i = s.index('<div class="rv2">')
    # fim da grade .rv2 contando aberturas/fechamentos de <div
    k, prof = i, 0
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        prof += 1 if m.group(0) != '</div>' else -1
        if prof == 0:
            k = i + m.end(); break
    velho = s[i:k]
    assert 'id="tjpr-estagio-voluntariado"' in velho and 'id="tjpr-estagio-residencia-juridica"' in velho
    ph = re.search(r'<div class="ph" data-bx-keep="">.*?seleção, admissão e rotina do residente\.</span></div>', velho, re.S).group(0)
    return s[:i] + residencia(ph) + '\n' + voluntariado() + s[k:]


def previa(s, v):
    corpo = s[s.index('<div class="v-o'):]
    for arq in LINKS:   # na prévia, os PDFs pendentes abrem a cópia local
        corpo = corpo.replace(f'href="#pendente-{arq}"', f'href="../forms/modernos/{arq}"')
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta content="width=device-width,initial-scale=1" name="viewport">'
            f'<title>Prévia · release 8 · {v}</title>{FONTES}</head><body style="margin:0;background:#fff">' + corpo + '</body></html>')


# só o contato das instituições (o mesmo número segue na lista de telefones da Divisão de Seleção, que o usuário manteve)
TELEFONE = ('<span><span class="phones"><a href="tel:+554132285703">(41) 3228-5703</a></span></span></p>',
            '<span><span class="phones"><a href="tel:+554132285973">(41) 3228-5973</a></span></span></p>')

for v in ('A',):
    s = (R7 / f'estagiario-release7-{v}.html').read_text(encoding='utf-8')
    s = troca(s, f' r7 r7-{v.lower()}"', f' r7 r7-{v.lower()} r8 r8-{v.lower()}"')
    s = secao(s)
    s = troca(s, *TELEFONE)
    a = s.index('<style', s.index('id="tjpr-estagio-conteudo"'))
    b = s.index('</style>', a)
    s = s[:b] + CSS + s[b:]
    for pref, txt in (('', s), ('previa-', previa(s, v))):
        with open(D / f'{pref}estagiario-release8-{v}.html', 'w', encoding='utf-8', newline='\n') as f:
            f.write(txt)
pend = [a for a, u in LINKS.items() if not u]
print('ok' + (f' · {len(pend)} PDFs com link pendente' if pend else ''))
