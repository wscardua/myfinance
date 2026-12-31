# UX-14 — Consulta de criptoativos em várias carteiras

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Depois de selecionar as carteiras autorizadas na [FEATURE 32](../features/FEATURE-32.md), qual deve ser a primeira organização da consulta? Manter as duas visualizações disponíveis na mesma avaliação.

| Opção | Organização inicial | Benefício e risco |
|---|---|---|
| A · Por carteira | Mostrar cada local de guarda e seus ativos. | Facilita conferir o extrato da corretora. Um mesmo ativo pode aparecer em vários grupos. |
| B · Por criptoativo | Mostrar cada posição consolidada e expandir para consultar a distribuição por carteira. | Facilita conhecer a quantidade total. Exige deixar visível como consultar cada local de guarda. |

![Duas carteiras com bitcoin e ethereum, agrupadas por carteira ou por ativo](14-criptoativos.png)

**Opção B aprovada em 31/12/2026.** No [exemplo fictício](14-criptoativos.svg), a posição de 0,0500 BTC reúne 0,0300 BTC na corretora e 0,0200 BTC na carteira pessoal. As linhas de detalhe explicam a posição e não entram novamente no total. O MyFinance acompanha o patrimônio sem custodiar ativos.

## Fluxo e contrato aprovados

- Usar a [PB-10](../contracts/10-carteira.md) para o resumo e as posições. Usar GetValuationBreakdown em Financial por espaço, avaliação, agrupamento, ativo ou carteira e página. Manter a seleção explícita e o mesmo corte ao alternar. Revalidar todo o escopo a cada consulta.
- Consolidar apenas identidades confirmadas no [catálogo](../adr/ADR-049.md). Exibir a quantidade disponível e o trânsito separadamente, contando o principal uma única vez. Não agrupar ativos apenas pelo símbolo.
- Indicar fontes, datas e cotações defasadas. Sem preço, preservar a quantidade e sinalizar a avaliação parcial ou indisponível. Manter a ocultação de valores nos detalhes e permitir expansão pelo teclado.
- Conferir consistência entre abas e páginas, transferência em trânsito, símbolos iguais de ativos diferentes, perda de acesso e expiração da avaliação. Descartar dados afetados antes de consultar novamente.

**Histórico · 31/12/2026.** Aprovada a opção B. A opção A continua disponível na mesma avaliação, sem nova seleção de carteiras.
