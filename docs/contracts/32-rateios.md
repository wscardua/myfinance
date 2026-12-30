# PB-32 — Revisão de rateios em orçamentos e projetos

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-045](../adr/ADR-045.md) exige reavaliar vínculos após correções, reversões e cancelamentos. A [MD-12](../data-model/12-planejamento.md) limita a soma atribuída à mesma despesa dentro de cada plano. A decisão trata da redução de uma despesa que deixa o rateio anterior acima do valor corrigido.

| Opção | Revisão | Consequência |
|---|---|---|
| A · Ajuste manual | Mostrar os valores anteriores e pedir que o usuário informe os novos valores. | Permite escolher exatamente onde reduzir. Exige refazer o cálculo para cada item. |
| B · Sugestão proporcional | Apresentar um rateio proporcional editável e exigir confirmação. | Reduz o trabalho em planos com muitos itens. O usuário precisa revisar a sugestão quando a redução se refere a um único item. |

## Decisão aprovada · 30/12/2026

**Opção B.** Uma despesa de R$ 600 foi distribuída entre dois itens de um projeto em R$ 400 e R$ 200. Após a correção para R$ 450, sugerir R$ 300 e R$ 150. Se a redução de R$ 150 couber apenas ao primeiro item, permitir R$ 250 e R$ 200. O usuário também pode deixar parte do valor sem atribuição.

- Preservar a correção financeira independentemente da revisão do plano. Suspender o rateio incompatível, preservar o histórico e sinalizar os indicadores afetados conforme o [ADR-023](../adr/ADR-023.md). Contar a despesa corrigida uma única vez no consolidado autorizado.
- Reavaliar cada plano separadamente. Um rateio ainda válido permanece intacto. Não revelar vínculos em outros planos. Em cancelamento integral ou ausência de substituição identificada, suspender os vínculos afetados sem propor redistribuição para outra despesa.
- Financial calcula a proporção na moeda de origem com [precisão decimal](../data-model/06-precisao.md). Distribuir unidades mínimas restantes pelas maiores frações, com desempate estável pelo identificador do item. Se faltar base válida para o cálculo, oferecer revisão manual.

### Contrato aprovado

Chamadas unárias de Planning para o desktop autenticado. Campos obrigatórios salvo indicação contrária. Consultar Financial pelo contrato público e revalidar permissões do workspace, plano, itens e despesa.

- PreviewAllocationReview recebe 1 · workspace_id, 2 · plan_id e 3 · fact_id strings UUID. Retornar 1 · plan_version e 2 · fact_version int64 positivas, 3 · available_amount Money e 4 · items lista de itens com 1 · item_id string UUID, 2 · previous_amount Money e 3 · suggested_amount Money opcional. Mostrar o saldo ainda sem atribuição.
- ConfirmAllocationReview recebe 1 · context [WriteContext](06-operacoes.md), 2 · plan_id e 3 · fact_id strings UUID, 4 · plan_version e 5 · fact_version int64 positivas e 6 · allocations lista completa confirmada de pares 1 · item_id string UUID e 2 · amount Money. Exigir itens distintos, valores positivos na moeda de origem e soma limitada ao valor do fato no plano. Retirar um vínculo exige explicitar a retirada na revisão exibida antes da confirmação.
- Revalidar versões e acesso antes da gravação. Se o valor ou plano mudar, recusar todo o conjunto e renovar a revisão. Suprimir dados privados após revogação. Gravar os vínculos do plano atomicamente e retornar 1 · plan_version int64 positiva. Recuperar o recibo pela [PB-01](01-gravacoes.md) em caso de resposta perdida.

### Persistência e verificações previstas

Em planning.fact_allocations, registrar a versão do fato, a revisão do rateio em BIGINT positivo e o estado de cada vínculo. Identificar cada revisão por workspace, plano, fato, item e revisão. Preservar o histórico e impedir mais de um vínculo vigente por item e fato no mesmo plano. A sugestão é transitória.

Conferir o exemplo em um projeto e manter intacta uma atribuição de R$ 100 da mesma despesa em um orçamento. Conferir R$ 450 no consolidado autorizado antes e depois da revisão, inclusive ao aceitar a alternativa manual de R$ 250 e R$ 200. Testar arredondamento, nova correção antes de confirmar, perda de acesso e repetição da confirmação. Verificar que a revisão não cria movimentações financeiras.
