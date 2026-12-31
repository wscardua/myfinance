# MD-12 — Orçamentos, projetos e metas

**Opção B aprovada** · v1.7 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

O [ADR-045](../adr/ADR-045.md) permite atribuir valores de um fato financeiro a vários itens de um plano e vincular vários fatos ao mesmo item. Comparar despesas por competência. O mesmo gasto pode aparecer no orçamento mensal e no projeto, mas entra uma única vez no consolidado. Financial fornece os fatos e as [reservas](../adr/ADR-040.md) pelos contratos autorizados. Planning mantém planos, metas e projeções.

## Decisão estrutural

Como representar os itens planejados e seus vínculos com as despesas realizadas?

| Opção | Organização | Consequência |
|---|---|---|
| A · Estruturas independentes | Manter itens e atribuições separados para orçamentos e projetos. | Facilita regras específicas, mas duplica as verificações de alocação e as consultas de comparação. |
| B · Estrutura comum de itens e atribuições | Manter cadastros distintos de orçamentos e projetos e compartilhar a estrutura de planos, itens e vínculos por valor. | Centraliza as regras de comparação. Exige garantir a origem de cada plano e respeitar as permissões específicas de cada recurso. |

## Decisão aprovada · 30/12/2026

**Opção B.** Cada orçamento ou projeto conserva sua identidade, período e controle de acesso. Reutilizar a estrutura de itens e atribuições. Manter as metas independentes, com vínculo opcional ao projeto. Não compartilhar automaticamente informações entre os participantes de cada plano.

### Recorte físico aprovado

Planning mantém as tabelas no schema planning. Exigir workspace_id UUID e aplicar as [chaves compostas](01-chaves.md) aos vínculos do espaço. Entidades com identidade própria têm id UUID como chave primária. Usar [precisão decimal](06-precisao.md) e preservar a moeda de cada valor.

| Tabelas | Dados e integridade |
|---|---|
| budgets, budget_periods | Guardar regras de recorrência e períodos com início e fim em DATE. Exigir fim igual ou posterior ao início. Indexar por workspace, orçamento e período. |
| budget_reallocation_previews | id UUID, plan_id UUID, author_id UUID, plan_version BIGINT, expires_at TIMESTAMPTZ e composição revisada com itens, valores e versões de origem. Indexar o vencimento. Restringir ao autor e espaço autorizados. |
| budget_reallocations | plan_id, source_item_id, target_item_id e author_id UUID, amount NUMERIC positivo, currency_code TEXT, revision BIGINT, confirmed_at TIMESTAMPTZ. Vincular os dois itens distintos ao mesmo plano orçamentário por workspace, plano e id. Exigir unicidade por workspace, plano e revisão. Preservar os limites anteriores e posteriores e a referência à intenção confirmada. |
| projects, milestones | Preservar titularidade, [visibilidade](02-acesso.md), marcos e prazos. Revalidar a [permissão de edição](../adr/ADR-188.md) antes de salvar. |
| plans | budget_period_id UUID ou project_id UUID. Exigir exatamente uma referência válida no mesmo workspace. |
| plan_items | plan_id UUID, description TEXT, base_amount NUMERIC, currency_code TEXT. Indexar por workspace e plano. Nos orçamentos recorrentes, separar o limite base da margem positiva trazida por categoria conforme a [FEATURE 12](../features/FEATURE-12.md). |
| fact_allocations | plan_id UUID, item_id UUID, fact_id UUID, amount NUMERIC e currency_code TEXT. Referenciar plan_items por (workspace_id, plan_id, item_id) contra a chave única (workspace_id, plan_id, id) para impedir vínculos com itens de outro plano. Indexar por workspace, plano e fato para conferir os valores atribuídos. |
| goals, goal_reservations, goal_projects | Preservar o alvo, a moeda e o prazo da [meta](../features/FEATURE-14.md). Vincular reservas autorizadas e projetos sem copiar saldos ou gerar lançamentos. Impedir repetição do mesmo vínculo. Em goal_projects, usar referências compostas ao espaço e unicidade por (workspace_id, goal_id, project_id). Em goal_reservations, identificar a reserva uma vez por espaço e meta. |

- Validar o fato no contrato de Financial. Controlar a soma atribuída por fato dentro de cada plano na moeda de origem, inclusive em gravações concorrentes. A atribuição pode superar o orçamento de um item, evidenciando o excesso, sem ultrapassar o valor do fato no plano.
- Reavaliar vínculos após correção, reversão ou cancelamento. Para o consolidado, usar a identidade do fato e o valor autorizado, evitando somar as duas visões. Não expor vínculos privados em totais derivados conforme [REV-03 e REV-04](../architecture/REVIEW.md).
- Para a [UX-13](../ux/13-meta-projeto.md), derivar os indicadores dos vínculos autorizados na mesma data e moeda. Revalidar a identidade da reserva pelo contrato de Financial. Desvincular um projeto não remove a reserva nem altera o alvo.
- Separar a evolução da meta da cobertura do [projeto](../features/FEATURE-15.md). Comparar na mesma moeda e data de referência. Uma [simulação](11-simulacoes.md) não altera os planos efetivos.

Na [UX-12](../ux/12-orcamento.md), cada remanejamento confirmado reduz um limite e aumenta o outro em igual valor. Somar ao limite base a margem trazida e o ajuste líquido do período. Subtrair despesas reconhecidas por competência para calcular a margem restante. Se o acúmulo estiver ativo, transportar apenas o restante positivo, sem repetir o ajuste no limite base seguinte. Manter o histórico mesmo após o descarte da prévia.

A [PB-32](../contracts/32-rateios.md) acrescenta a fact_allocations a versão do fato, a revisão positiva do rateio em BIGINT e o estado do vínculo. Identificar cada revisão por workspace, plano, fato, item e revisão. Aplicar unicidade parcial por workspace, plano, fato e item para vínculos vigentes. Preservar rateios suspensos no histórico. Gravar o novo conjunto confirmado em uma transação.

A [PB-33](../contracts/33-reservas.md) mantém as realocações no domínio Financial. Planning preserva a identidade da reserva em goal_reservations e consulta a cobertura atual autorizada sem criar um novo vínculo a cada mudança de conta.

### Verificações previstas

Após reduzir de R$ 600 para R$ 450 uma despesa distribuída em R$ 400 e R$ 200, conferir a sugestão de R$ 300 e R$ 150. Preservar uma atribuição de R$ 100 em outro plano. O consolidado autorizado continua em R$ 450.

Uma hospedagem de R$ 600 aparece no orçamento mensal e no projeto de viagem. O consolidado registra R$ 600. Dentro do projeto, atribuições de R$ 400 e R$ 200 esgotam o valor. Rejeitar nova atribuição de R$ 1 ao mesmo fato nesse plano.

Uma reserva autorizada de R$ 18.000 atende a 90% de uma meta de R$ 20.000 e cobre 60% de um projeto de R$ 30.000. Restam R$ 12.000 sem cobertura no projeto. Vincular novamente a meta não altera esses resultados.

Se um membro puder consultar o orçamento e a despesa, mas perder acesso ao projeto, manter o gasto autorizado no orçamento e ocultar o projeto, seus vínculos e totais. Uma meta vinculada não amplia esse acesso.

### Conclusão de atividades · [UX-43](../ux/43-encerramento-projetos.md) aprovada em 31/12/2026

Em planning.projects, manter version BIGINT positiva, activities_completed_at TIMESTAMPTZ e completed_by UUID opcionais, preenchidos juntos apenas após confirmação válida. Preservar a referência histórica do titular e indexar a listagem por espaço, estado de conclusão e projeto. A situação de titularidade é independente. Não armazenar quitação como consequência da conclusão.

Em planning.project_completion_previews, registrar projeto, autor e espaço UUID, versão do projeto BIGINT positiva, referências versionadas das dependências autorizadas e expires_at TIMESTAMPTZ indexado para descarte. Referenciar o projeto no mesmo espaço. Conservar o recibo da intenção independentemente da prévia. Não copiar dados ou saldos de recursos restritos.

Na confirmação da [PB-33](../contracts/33-reservas.md), gravar conclusão, versão, auditoria, intenção e evento atomicamente. Preservar vínculos existentes com metas, reservas, documentos, fatos e compromissos. A situação financeira é derivada na consulta pelos contratos autorizados conforme o corte de referência.

## Limites recorrentes · [UX-44](../ux/44-orcamentos-recorrentes.md) · 31/12/2026

Em Planning, vincular orçamento, categoria e período ao mesmo workspace por chaves compostas. Registrar IDs e autor UUID, revisão BIGINT positiva, valor NUMERIC na moeda do orçamento e instante de confirmação TIMESTAMPTZ. Preservar histórico.

- budget_limit_rules guarda a base por período inicial. Indexar por espaço, orçamento, categoria e início. Manter uma revisão ativa por chave. A próxima vigência delimita a anterior.
- budget_limit_exceptions guarda o limite absoluto exclusivo do período, com uma revisão ativa por chave de período e categoria no orçamento. Registrar a retirada explícita quando a nova base substituir a exceção.
- budget_limit_previews guarda o pedido, autor, espaço, versão do orçamento, versões das dependências e composição revisada. Indexar expires_at TIMESTAMPTZ para descarte. Manter recibos independentes da expiração conforme a [PB-32](../contracts/32-rateios.md).
