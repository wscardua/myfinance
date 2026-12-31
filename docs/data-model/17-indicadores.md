# MD-17 — Indicadores e agregações do dashboard

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-04](../architecture/ARQ-04-data.md) prevê consultas diretas e agregações reconstruíveis quando necessárias. O [ADR-023](../adr/ADR-023.md) exige identificar impactos na mesma transação dos fatos financeiros e sinalizar resultados defasados até a atualização. A decisão abaixo trata dos indicadores derivados do [dashboard](../features/FEATURE-01.md). Os [saldos atuais](05-contas.md) e as [posições de criptoativos](07-criptoativos.md) continuam atualizados na transação de origem.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Consulta direta | Calcular os totais de receitas e despesas a partir dos fatos autorizados em cada consulta. | Simplifica a consistência. Consultas repetidas sobre períodos longos podem percorrer muitos fatos. |
| B · Agregações seletivas | Manter resumos diários reconstruíveis para consultas recorrentes de receitas e despesas. Usar consultas diretas para detalhes e casos sem cobertura válida. | Pode reduzir o trabalho de leitura. Exige controle de atualização, permissões e custo de armazenamento. |

## Decisão aprovada · 30/12/2026

**Opção B.** Persistir resumos diários reconstruíveis de receitas e despesas. Consultar diretamente a origem para detalhes e períodos sem cobertura válida. Começar com totais aditivos por dia, moeda e categoria, separados por recurso e por regime de caixa ou competência. Incluir despesas sem categoria em grupo próprio. Usar resumos apenas quando a composição puder ser autorizada integralmente e cada fato entrar uma única vez. Se houver permissões diferentes dentro de um grupo, consultar os fatos autorizados pelo contrato de Financial.

### Recorte físico aprovado

Analytics mantém as tabelas no schema analytics. Aplicar as [chaves por workspace](01-chaves.md), a [precisão decimal](06-precisao.md) e as [REV-03, REV-04, REV-07 e REV-08](../architecture/REVIEW.md). Financial continua responsável pelos cálculos financeiros e Planning pelas projeções.

| Tabela | Dados e integridade |
|---|---|
| metrics | Identificar a métrica, unidade, regime, versão da fórmula e dimensões permitidas. Distinguir totais aditivos de percentuais e índices. |
| aggregations | Registrar workspace, métrica e versão, data civil, recurso, moeda, categoria quando aplicável, valor NUMERIC, corte de origem e instante de atualização. Garantir uma linha vigente por combinação, inclusive para itens sem categoria. Indexar por workspace, recurso, métrica e período. |
| aggregation_dependencies | Vincular o resumo às dependências necessárias para conferir permissões e localizar períodos afetados. Indexar no sentido inverso por workspace e origem. |

- Ao corrigir um lançamento retroativo, identificar os grupos anteriores e novos afetados. Usar os impactos registrados com o [outbox](../adr/ADR-009.md) e a fila existente. Conferir a atualidade antes da leitura, inclusive antes de o worker receber o evento.
- Recalcular somente os grupos afetados. Repetir o processamento não soma o mesmo fato duas vezes. Impedir que um resultado antigo substitua uma revisão mais recente. Sinalizar defasagem e consultar a fonte vigente quando a decisão exigir dados atuais.
- Revalidar permissões antes de exibir, inclusive em respostas da IA e notificações. Revogação bloqueia imediatamente o resultado dependente. Uma indicação de defasagem não permite revelar conteúdo restrito.
- Preservar a [metodologia da saúde financeira](../business-rules/03-inteligencia-artificial.md) e os [cenários de planejamento](../business-rules/02-planejamento.md). Não somar saldos diários, percentuais, cenários ou moedas diferentes. Medir custo de escrita, tempo de consulta e atraso de atualização conforme [L13](../architecture/GAPS.md).

Para a [UX-22](../ux/22-saude-financeira.md), usar as métricas versionadas e suas dependências para reconstruir os períodos autorizados. Identificar em aggregations, para saúde financeira, início e fim da janela em DATE, versão do método, dimensão, peso e contribuição NUMERIC quando disponível, composição das dimensões válidas, cobertura e motivo de indisponibilidade. Preservar a referência do escopo autorizado e o corte de origem. Indexar por espaço, escopo, fim da janela e versão. Não combinar avaliações de composições distintas nem persistir zero para indicar ausência. Excluir simulações da série observada.

A [PB-22](../contracts/22-dashboard.md) permite exibir blocos independentes e repetir a consulta de uma seção no mesmo corte. Bloquear o painel se a sessão ou o acesso ao workspace não puderem ser validados. Remover resultados e totais dependentes de uma fonte revogada.

A [UX-03](../ux/03-dashboard.md) separa o corte do saldo livre das datas do resultado. A [PB-22](../contracts/22-dashboard.md) detalha a paginação e as preferências em analytics.dashboard_preferences, dashboard_layout_items e dashboard_seen_indicators. Não persistir valores financeiros nessas preferências.

### Verificações previstas

Uma despesa de R$ 120, inicialmente em alimentação, passa para transporte. Se os totais anteriores eram R$ 500 e R$ 200, os novos totais são R$ 380 e R$ 320. O gasto consolidado permanece R$ 700, mesmo após repetir o processamento. Se o acesso à conta for revogado antes do recálculo, o resumo anterior não pode revelar seu valor.

Se uma correção mudar também a data, recalcular os dias de origem e destino. Até a atualização, sinalizar a pendência nos dois períodos. Ao comparar períodos, manter a mesma base de caixa ou competência e evitar sobreposição entre resumos e fatos consultados diretamente.
