# PB-10 — Avaliação da carteira de criptoativos

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 32](../features/FEATURE-32.md) oferece controle patrimonial sem custódia. Financial calcula as [posições autorizadas](../data-model/07-criptoativos.md) e seleciona [preços e taxas de câmbio](../data-model/08-cotacoes.md) conforme a [RN-01.03](../business-rules/01-nucleo-financeiro.md). A decisão trata de como manter a correspondência entre o total exibido e as posições quando uma cotação muda durante a consulta.

| Opção | Contrato | Consequência |
|---|---|---|
| A · Resposta completa | Enviar o resumo e todas as posições em uma chamada. | Simplifica a leitura de carteiras pequenas. O volume da resposta aumenta com o número de ativos e carteiras. |
| B · Resumo e detalhes por avaliação | Enviar o resumo e a primeira página juntos. Usar a mesma referência de avaliação nas páginas seguintes. | Evita carregar a lista inteira no cliente. Exige preservar as referências usadas e revalidar o acesso em cada página. |

## Decisão aprovada · 30/12/2026

**Opção B.** Devolver o resumo e a primeira página juntos. Vincular as páginas seguintes à mesma avaliação. Fixar a data de avaliação, o [corte de conhecimento](../adr/ADR-019.md), o conjunto autorizado de carteiras e as versões de posições, mapeamentos, preços e câmbio. Uma atualização explícita inicia outra avaliação. Uma coleta diária não altera o total de uma consulta já aberta.

### Contrato aprovado

Consulta unária GetPortfolioValuation no domínio Financial. Usar os [tipos comuns](04-compatibilidade.md) e a [paginação estável](03-paginacao.md). Campos obrigatórios salvo indicação contrária.

| Mensagem | Campos numerados | Regra |
|---|---|---|
| PortfolioRequest | 1 · workspace_id string UUID, 2 · wallet_ids repeated string UUID, 3 · as_of Timestamp opcional, 4 · page PageRequest opcional, 5 · valuation_id string UUID condicional | Exigir seleção explícita de uma ou mais carteiras autorizadas. Na continuação, exigir a referência e o cursor da mesma avaliação. |
| PortfolioValuation | 1 · valuation_id string UUID, 2 · as_of e 3 · known_at Timestamp, 4 · coverage enum, 5 · valued_amount Money opcional, 6 · positions repeated PositionValue, 7 · page PageInfo | Usar o mesmo resumo do conjunto completo em todas as páginas. Apresentar a moeda do workspace. |
| PositionValue | 1 · asset_id string UUID, 2 · quantity e 3 · in_transit AssetQuantity, 4 · native_value e 5 · converted_value Money opcionais, 6 · price e 7 · exchange QuoteReference opcionais, 8 · reasons repeated string | Consolidar por ativo. O total de quantidade inclui o principal em trânsito uma vez. Mostrar o trânsito separado do disponível. |
| QuoteReference | 1 · source string, 2 · reference_at Timestamp, 3 · revision string, 4 · stale bool, 5 · value string decimal, 6 · currency string | Identificar fonte, instante, revisão, defasagem e valor. No câmbio, converter da moeda de preço para a do workspace. |

- Classificar a cobertura em UNSPECIFIED = 0 inválido, COMPLETE = 1, PARTIAL = 2 ou UNAVAILABLE = 3. Para cobertura parcial, retornar o subtotal avaliado de todas as páginas. Se nenhuma posição puder ser avaliada, omitir o valor. Para carteira sem posições, devolver COMPLETE com lista vazia e total zero. Nunca atribuir zero a uma posição sem preço.
- Priorizar a cotação manual válida e autorizada antes da [automática](../adr/ADR-087.md). Validar preço e câmbio separadamente. Preservar a quantidade sem preço e o valor nativo sem câmbio. Aplicar a tolerância somente à avaliação patrimonial. Manter os detalhes privados fora da [explicação externa por IA](../adr/ADR-230.md).
- Revalidar o escopo completo antes de cada resposta. Ao perder acesso a uma fonte ou carteira, retirar o resumo e as páginas afetadas, impedir a reutilização da referência e solicitar nova avaliação autorizada. Se uma versão necessária ficar indisponível, impedir a mistura de versões e solicitar outra avaliação. Se a referência expirar, devolver FAILED_PRECONDITION com VALUATION_EXPIRED e descartar as páginas anteriores antes de reiniciar.
- A consulta não altera quantidades, liquidações, custo ou caixa. A interface não soma páginas nem substitui dados ausentes por zero.

### Distribuição por carteira · [UX-14](../ux/14-criptoativos.md)

A consulta inicial permanece GetPortfolioValuation por ativo. A expansão e a visão alternativa usam Financial sem criar outra avaliação.

| Mensagem ou RPC | Campos numerados | Regra |
|---|---|---|
| GetValuationBreakdown | 1 · workspace_id e 2 · valuation_id strings UUID, 3 · grouping enum, 4 · asset_id ou 5 · wallet_id string UUID opcionais e mutuamente exclusivos, 6 · page PageRequest opcional | BY_ASSET exige o ativo a expandir. BY_WALLET lista carteiras ou detalha a carteira indicada. Exigir referências pertencentes à seleção autorizada. |
| ValuationBreakdown | 1 · valuation_id string UUID, 2 · wallets repeated WalletSubtotal, 3 · positions repeated WalletPosition, 4 · page PageInfo | Retornar subtotais por carteira na lista ou posições no detalhe. Usar o resumo global da avaliação original. |
| WalletSubtotal | 1 · wallet_id string UUID, 2 · coverage enum, 3 · valued_amount Money opcional | Aplicar as mesmas regras de cobertura às posições na carteira. Exibir trânsito à parte, sem atribuí-lo às duas pontas. |
| WalletPosition | 1 · wallet_id string UUID, 2 · asset_id string UUID, 3 · available AssetQuantity, 4 · converted_value Money opcional, 5 · reasons repeated string | Quantidade disponível por identidade confirmada. Preservar referência às cotações da posição consolidada. |

Usar PositionValue.in_transit do resumo por ativo para distinguir a parcela em trânsito. Na visão por carteira, oferecer o trânsito em seção separada por ativo. A soma de quantidades disponíveis e trânsito de cada ativo deve corresponder a PositionValue.quantity, sem somar detalhes ao consolidado. Calcular no servidor. Vincular cada cursor à avaliação, agrupamento e filtro. Reiniciar a paginação ao alternar, sem trocar a avaliação. Descartar respostas tardias. Revalidar o escopo completo também nas expansões e retirar as duas visões se o acesso for revogado.

### Correspondência física aprovada

Reaproveitar a seleção temporária da PB-03 no PostgreSQL de Financial. Vincular seu id ao usuário, workspace, instantes as_of e known_at em TIMESTAMPTZ e versões das fontes. Referenciar os registros históricos da MD-07 e MD-08 sem duplicar o livro financeiro. Conservar somente as referências necessárias durante a validade da seleção. Medir o tempo de cálculo do conjunto e o custo de retenção conforme [L13](../architecture/GAPS.md).

### Verificações previstas

1. Exibir a primeira página e receber uma correção de preço antes da segunda. Conferir a segunda página contra o total original. Atualizar e verificar que a nova avaliação considera a revisão elegível.
2. Com dois ativos, um avaliado em R$ 500 e outro sem preço, retornar subtotal parcial de R$ 500. Se o único preço elegível expirar, preservar ambas as quantidades e indicar total indisponível na próxima avaliação.
3. Revogar acesso a uma carteira já incluída no total antes da próxima página. Impedir a exibição do total anterior e de qualquer detalhe que dependa dela.
4. Conferir o limite da RN-01.03 em duas avaliações. Com preço elegível de exatamente 24 horas, mostrar a avaliação com a defasagem. Um segundo depois, sem nova referência elegível, manter a quantidade sem atribuir preço zero.
5. Conferir 0,0300 BTC e 0,0200 BTC em carteiras distintas, total de 0,0500 BTC. Alternar durante uma atualização de preço e manter a avaliação original até atualização explícita. Repetir com principal em trânsito, ativo sem preço, símbolos iguais de identidades distintas e perda de acesso durante uma expansão.
