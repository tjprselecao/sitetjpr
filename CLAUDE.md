# sitetjpr — página de Estágio do TJPR

Testes de design da página de Estágio do portal do TJPR (CMS Liferay). Cada rodada fica em `releaseN/`
(`build-releaseN.py` gera as variantes A/B e prévias). Formulários dos candidatos, unidades e chefias ficam em `forms/`.

## Formulários em PDF

Ao criar, modernizar, reconstruir ou testar qualquer formulário PDF, use a skill **tjpr-formularios-pdf**
(`.claude/skills/tjpr-formularios-pdf/SKILL.md`). Regras principais:

- Padrão moderno SEGEP: biblioteca `forms/tjpr_formulario.py`; gerador de referência `forms/gerar-pdfs-modernos.py`;
  saída em `forms/modernos/`.
- Cabeçalho: logo TJPR + "SECRETARIA DE GESTÃO DE PESSOAS" / "SEGEP", sem divisão/seção; faixa em degradê marinho → petróleo.
- Open Sans em todo o documento (campos digitáveis em Helvetica 10); cores marinho `#002A3A` e petróleo `#008C95`;
  texto alinhado à esquerda; margens de 2 cm.
- Textos preservados palavra por palavra; só correções ortográficas aprovadas pelo usuário, listadas no gerador.
- Assinatura digital (campo /Sig com travas), sem "carimbo"; marcações exclusivas viram botões de opção.
- Antes de entregar: `forms/.venv/bin/python -I forms/testar_formulario.py <pasta-temporária> <pdfs>` e conferir os PNGs.
- Perguntar ao usuário o que for decisão dele (versão fiel × moderna, correções, assinatura, opções fechadas).
