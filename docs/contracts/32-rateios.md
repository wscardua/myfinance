# PB-32 — Revisão de rateios em orçamentos e projetos

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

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

## Remanejamento de limites · [UX-12](../ux/12-orcamento.md) · 31/12/2026

Complemento de Planning para a [FEATURE 12](../features/FEATURE-12.md). Manter a revisão de rateios de despesas independente. Usar os [tipos comuns](04-compatibilidade.md) e valores decimais exatos.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewBudgetReallocation | 1 · workspace_id, 2 · budget_id, 3 · period_id, 4 · source_item_id e 5 · target_item_id strings UUID, 6 · plan_version int64 positiva, 7 · amount Money | Exigir itens distintos do mesmo período, acesso de edição e valor positivo na moeda do orçamento limitado à margem disponível na origem. |
| BudgetReallocationPreview | 1 · preview_id string UUID, 2 · source e 3 · target BudgetLimitChange, 4 · expires_at Timestamp, 5 · warnings repeated string, 6 · can_confirm bool | Mostrar ambas as categorias, gastos a classificar e dados incompletos. Bloquear se não for possível apurar a margem com segurança. |
| BudgetLimitChange | 1 · item_id string UUID, 2 · base, 3 · carried, 4 · recognized, 5 · before_limit, 6 · after_limit, 7 · remaining, 8 · carry_before e 9 · carry_after Money | Mostrar eventual excesso restante com sinal. Informar transporte estimado antes e depois apenas quando o acúmulo estiver ativo. |
| ConfirmBudgetReallocation | 1 · context WriteContext da [PB-06](06-operacoes.md), 2 · preview_id string UUID | Revalidar autor, espaço, permissões, prazo, versão, itens, despesas e margem. Recusar prévia alterada e renovar a revisão. Retornar 1 · plan_version int64 positiva. |

Registrar, na mesma transação, os dois efeitos do ajuste, a nova versão e a intenção conforme a [PB-01](01-gravacoes.md) e a [MD-12](../data-model/12-planejamento.md). Impedir segunda aplicação da prévia. Repetir a mesma intenção autorizada recupera o recibo. Não mudar rateios, compromissos, reservas ou lançamentos.

**Verificações previstas.** Com limites de R$ 600 e R$ 300 e gastos de R$ 680 e R$ 150, transferir R$ 80 de margem da segunda categoria para a primeira. Conferir limites de R$ 680 e R$ 220 e margens de zero e R$ 70. Com acúmulo ativo apenas na segunda, o próximo limite disponível será R$ 370 sobre a base de R$ 300, mantidas as demais condições. Testar ajuste parcial, gasto concorrente, margem insuficiente, repetição e revogação de acesso.

## Alteração do limite recorrente · [UX-44](../ux/44-orcamentos-recorrentes.md) · 31/12/2026

Planning exige edição autorizada da categoria no orçamento do espaço. Recusar alcance indefinido. Na presença de exceção no período inicial, mostrar o conflito e exigir nova prévia com substituição explícita para prosseguir.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewBudgetLimitChange | 1 · workspace_id, 2 · budget_id, 3 · category_id e 4 · period_id strings UUID, 5 · plan_version int64 positiva, 6 · amount Money, 7 · scope LimitScope, 8 · replace_exception bool | Valor na moeda do orçamento. LimitScope admite 1 ONLY_PERIOD (exceção absoluta) e 2 FROM_PERIOD (nova base). Reservar zero para indefinido. |
| BudgetLimitPreview | 1 · preview_id string UUID, 2 · effects repeated PeriodEffect, 3 · end_exclusive_period_id string UUID opcional, 4 · expires_at Timestamp, 5 · exception_conflict bool, 6 · can_confirm bool | Mostrar fim exclusivo da regra ou vigência até o fim do orçamento. Incluir efeitos indiretos nos períodos já calculados. Sinalizar transporte futuro estimado. |
| PeriodEffect | 1 · period_id string UUID, 2 · before e 3 · after LimitComposition, 4 · estimated bool | Preservar exceções posteriores e reajustes agendados. |
| LimitComposition | 1 · base Money, 2 · exception Money opcional, 3 · carried, 4 · net_reallocated, 5 · effective_limit, 6 · recognized e 7 · remaining Money | Usar exceção no lugar da base quando presente. Somar transporte e remanejamento líquido uma vez. Deduzir gastos para obter a margem restante. |
| ConfirmBudgetLimitChange | 1 · context WriteContext da [PB-06](06-operacoes.md), 2 · preview_id string UUID | Conferir autor, espaço, permissões, validade, versão e dependências. Exigir nova revisão se o efeito mudar. Retornar 1 · plan_version int64 positiva. |

Gravar regra ou exceção, eventual retirada de exceção, versão, auditoria, intenção e evento atomicamente. Impedir reutilização da prévia e devolver o recibo em repetição autorizada da intenção conforme a [PB-01](01-gravacoes.md). Reavaliar alertas afetados sem criar operações financeiras.

**Verificação prevista.** Com acúmulo ativo, sem remanejamento e com R$ 450 reconhecidos em abril, elevar o limite apenas de abril de R$ 500 para R$ 600 aumenta o transporte de R$ 50 para R$ 150. A base de maio continua em R$ 500 e o limite efetivo passa a R$ 650. Testar também excesso, exceção concorrente, acesso revogado e confirmação repetida.
