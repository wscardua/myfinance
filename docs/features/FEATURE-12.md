# FEATURE 12 — ORÇAMENTO FINANCEIRO

**V1.0 · escopo funcional aprovado** · v1.10 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-32](../ux/32-alertas-planejamento.md) permite ativar separadamente avisos preventivos de orçamento, metas e projetos por usuário e espaço. Todos começam desligados. O desvio confirmado independe da preferência preventiva e atualiza a mesma ocorrência com nova revisão, mesmo se a previsão já tiver sido lida. Comparar a previsão provável e a despesa reconhecida separadamente com o limite efetivo da categoria no período. Alertar somente acima do limite.

**Revisão de rateios · [PB-32](../contracts/32-rateios.md).** Se a despesa corrigida ficar abaixo da soma atribuída, suspender o rateio incompatível e oferecer uma sugestão proporcional editável. Aplicar somente após confirmação.

- Orçamento mensal, anual e personalizado.
- Limites por categoria e subcategoria.
- Destacar as despesas reconhecidas [“A classificar”](PENDING.md) sem atribuí-las arbitrariamente a uma categoria. Preservar o total por competência e reavaliar os vínculos afetados após a classificação conforme o [ADR-045](../adr/ADR-045.md).
- Planejado versus realizado.
- Orçamentos recorrentes.
- Distribuição de recursos.
- Replanejamento. A [UX-12](../ux/12-orcamento.md) permite remanejar margem entre categorias do mesmo orçamento e período. Mostrar os dois limites antes e depois, a margem restante e o impacto no acúmulo opcional. Exigir confirmação e preservar o limite base recorrente, o total planejado, as despesas reconhecidas e o caixa.
- Alertas de excesso.
- Sugestões baseadas no histórico individual.

[Integração com o motor financeiro · ADR-045](../adr/ADR-045.md) · [Catálogo](INDEX.md)

## [Questão 9 aprovada · 30/12/2026](PENDING.md)

Em orçamentos recorrentes, permitir ativar o acúmulo por categoria. A opção começa desativada. Exibir separadamente o limite base, a margem trazida do período anterior e o total disponível para planejar.

Apurar o restante com as despesas reconhecidas por competência. Se o acúmulo estiver ativo, transportar somente a margem positiva. Mostrar excessos no período de origem. O acúmulo não cria reservas, movimentações ou previsões de caixa e não altera o limite base.

**[MD-12 aprovada · 30/12/2026](../data-model/12-planejamento.md).** O limite de atribuição de cada despesa vale por plano. No consolidado, contar a despesa uma única vez, mesmo se também estiver vinculada a um projeto.

**[UX-44](../ux/44-orcamentos-recorrentes.md) · 31/12/2026.** Ao editar o limite de uma categoria, escolher “Só este período” ou “A partir deste período”. Mostrar o alcance até o próximo reajuste ou fim do orçamento, as exceções preservadas e o efeito sobre a margem acumulada antes da confirmação.
