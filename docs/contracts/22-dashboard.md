# PB-22 — Disponibilidade dos indicadores do dashboard

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 01](../features/FEATURE-01.md) reúne indicadores de várias origens. A [MD-17](../data-model/17-indicadores.md) permite agregar dados com cobertura válida e consultar a origem quando necessário. A decisão trata de uma falha localizada depois de validar a sessão e o acesso ao workspace.

| Opção | Resposta | Consequência |
|---|---|---|
| A · Painel completo | Aguardar todos os blocos solicitados. Se uma consulta falhar, repetir a consulta conjunta. | Simplifica o controle da resposta. Uma falha em metas pode impedir a consulta dos saldos. |
| B · Disponibilidade por bloco | Exibir blocos válidos e independentes. Identificar os indisponíveis e permitir nova consulta seletiva. | Mantém os dados úteis disponíveis. Exige conferir dependências, filtros e datas de referência para evitar totais inconsistentes. |

## Decisão aprovada · 30/12/2026

**Opção B.** Exibir os blocos válidos e independentes e permitir nova consulta seletiva dos indisponíveis. Uma indisponibilidade isolada nas metas pode preservar saldos e vencimentos. Uma falha na validação da sessão ou do workspace bloqueia todo o painel. Se uma fonte perder autorização, retirar imediatamente os indicadores e totais que dependem dela. Quando for impossível delimitar o impacto, suspender a exibição do conjunto afetado até nova validação.

### Contrato aprovado

GetDashboard é uma chamada unária de Analytics. Reutilizar os contratos públicos dos domínios conforme as [REV-03 e REV-04](../architecture/REVIEW.md). Os campos são obrigatórios salvo indicação contrária.

| Mensagem | Campos numerados | Regra |
|---|---|---|
| DashboardRequest | 1 · workspace_id string UUID, 2 · start e 3 · end CivilDate, 4 · currency string, 5 · account_ids repeated string UUID, 6 · sections repeated enum, 7 · context_id string UUID opcional, 8 · free_balance_cutoff CivilDate opcional | Validar escopo e filtros. Para repetir uma seção, indicar a referência original. |
| DashboardResponse | 1 · context_id string UUID, 2 · known_at Timestamp, 3 · sections repeated DashboardSection | Vincular a referência ao usuário, workspace, período, moeda, filtros e corte das fontes. |
| DashboardSection | 1 · kind enum, 2 · status enum, 3 · data mensagem tipada opcional, 4 · reason_code string opcional, 5 · as_of Timestamp | Distinguir disponível, parcial e indisponível. Omitir o conteúdo indisponível. Indicar limitações sem revelar recursos privados. |
| HealthSummary | 1 · score string decimal opcional, 2 · coverage string decimal, 3 · method_version string, 4 · period_start e 5 · period_end CivilDate, 6 · limitations repeated string | Exibir somente a nota observada elegível, sem substituir dados ausentes por zero. |

- Financial fornece os saldos e calcula os efeitos financeiros. Planning mantém [projeções e indicadores de déficit](13-projecoes.md). Reutilizar a [avaliação da carteira](10-carteira.md) no mesmo corte. Um subtotal autorizado e identificado como parcial não pode aparecer como patrimônio completo.
- Aplicar as [RN-03.01 e RN-03.02](../business-rules/03-inteligencia-artificial.md) à saúde financeira. Exigir pelo menos 80% de cobertura e as três dimensões obrigatórias. Distinguir falta de dados, nota válida igual a zero e falha de consulta.
- Revalidar o acesso ao repetir uma seção. Se não for possível reproduzir o corte, devolver FAILED_PRECONDITION com DASHBOARD_CONTEXT_EXPIRED e renovar o conjunto. Não combinar respostas de espaços, filtros ou referências diferentes. Manter valores ocultos nas [situações previstas](../adr/ADR-266.md).
- Reutilizar métricas e dependências da MD-17. A referência temporária do painel registra filtros e versões consultadas durante a validade da consulta. Não criar outra fonte de saldos nem manter transação aberta entre chamadas. Medir custo, latência e retenção conforme [L13](../architecture/GAPS.md).

### Complemento de especificação · UX-03 · 30/12/2026

Aplicar a [ordem padrão da UX-03](../ux/03-dashboard.md) somente sem personalização ou após restauração. Para saldo livre, exigir free_balance_cutoff e exibir o corte inclusivo do [ADR-041](../adr/ADR-041.md), independente do filtro de resultado. Reutilizar FreeBalanceSummary e PeriodCashSummary descritos na UX-03. Financial calcula os valores e Analytics compõe a resposta. Uma mudança de corte exige novo contexto.

Chamadas unárias de Analytics para o desktop. Derivar o usuário da sessão. Exigir workspace_id string UUID como campo 1 em cada pedido abaixo. Revalidar recursos e acesso em cada página ou gravação. Campos obrigatórios salvo indicação contrária.

| Método | Demais campos do pedido | Resposta e regras |
|---|---|---|
| ListDashboardDueItems | 2 · context_id string UUID, 3 · page [PageRequest](03-paginacao.md) opcional | 1 · items lista de DueItem, 2 · page PageInfo. Padrão de 5 linhas, máximo de 50 por página como parâmetros iniciais. Ordenar por vencimento e UUID. Vincular cursor à seção, destinatário, filtros e corte. Em contexto expirado, renovar o conjunto. |
| GetDashboardPreferences | Nenhum | 1 · revision int64 positiva, 2 · initial_period enum, 3 · customized bool, 4 · indicators lista de IndicatorChoice autorizados, 5 · unseen lista de identificadores de novidades autorizadas. Sem atalho salvo, usar mês atual. |
| SaveDashboardPreferences | 2 · expected_revision int64 positiva, 3 · intent_key string, escolha exclusiva entre 4 · initial_period enum, 5 · layout lista encapsulada de IndicatorChoice ou 6 · restore_layout bool verdadeiro | Retornar as preferências atualizadas. Validar o atalho, a ordem e os indicadores permitidos. Restaurar somente a disposição. Preservar opções ocultas por falta de acesso sem expor seus identificadores. |
| MarkDashboardIndicatorsSeen | 2 · indicator_ids lista explícita de identificadores distintos e 3 · intent_key string | Retornar as preferências atuais. Marcar apenas as novidades autorizadas vistas na seleção original. Uma repetição não abrange novidades posteriores. |

DueItem contém 1 · commitment_id string UUID, 2 · due_date CivilDate, 3 · direction enum, 4 · outstanding Money na moeda de origem e 5 · overdue bool. Consultar pelo contrato da [MD-09](../data-model/09-compromissos.md) os compromissos autorizados em aberto com vencimento conhecido até o corte, inclusive vencidos. Usar o corte do saldo livre também ao solicitar vencimentos isoladamente. Informar obrigações sem vencimento à parte, sem inventar datas. Exibir residuais e evitar repetir parcelas incorporadas à fatura. Não somar a página ao saldo livre. Não usar previsões como liquidações.

IndicatorChoice contém 1 · indicator_id string e 2 · visible bool. A ordem da lista define a posição. No pedido de disposição, usar 5 · layout com 1 · indicators repeated IndicatorChoice. O atalho admite mês atual, mês anterior ou ano atual. Rejeitar duplicatas e campos inválidos. Aplicar [PB-01](01-gravacoes.md) e [PB-02](02-conflitos.md) nas escritas. Não registrar valores ou intervalos de consulta nas preferências. Recuperar o estado vigente antes de mostrar novidades em outro dispositivo.

### Composição e evolução · [UX-22](../ux/22-saude-financeira.md) · 31/12/2026

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetHealthDetails | 1 · workspace_id e 2 · context_id strings UUID, 3 · period_end CivilDate, 4 · page PageRequest opcional | Analytics valida a referência do dashboard, o período observado e as fontes em cada página. Usar o último dia do mês completo de referência. |
| HealthDetails | 1 · summary HealthSummary, 2 · dimensions repeated HealthDimension, 3 · history repeated HealthPeriod, 4 · page PageInfo | Abrir pela composição. Vincular o histórico paginado ao mesmo corte e escopo. |
| HealthDimension | 1 · kind enum, 2 · required bool, 3 · weight string decimal, 4 · score e 5 · contribution strings decimais opcionais, 6 · reason_code string opcional | Informar peso nominal e nota válida, inclusive zero. Se faltar dado, indicar a limitação sem revelar fontes privadas. |
| HealthPeriod | 1 · summary HealthSummary, 2 · included_dimensions repeated enum, 3 · comparable bool, 4 · reason_code string opcional | Ordenar por mês de referência decrescente. Mostrar variações somente entre períodos equivalentes, com mesma composição, método e escopo autorizado. |

Financial aplica as [RN-03.01 e RN-03.02](../business-rules/03-inteligencia-artificial.md) sobre três meses completos. A contribuição em pontos corresponde à nota da dimensão vezes seu peso dividido pelo peso total válido. Calcular antes de arredondar a apresentação. Sem nota elegível, omitir as contribuições à nota geral e manter os indicadores válidos. Na ausência de histórico, mostrar a composição atual. Preservar a ocultação inclusive nos textos acessíveis. Em revogação, retirar os resultados dependentes e renovar a consulta autorizada.

### Correspondência física

Acrescentar free_balance_cutoff DATE anulável quando a seção não for solicitada. Em analytics.dashboard_contexts, manter id UUID primário, workspace_id e user_id UUID, início e fim DATE, moeda TEXT, known_at e expires_at TIMESTAMPTZ obrigatórios. Garantir unicidade de (workspace_id, id) e indexar o vencimento para descarte. Vincular filtros e referências às versões consultadas, sem copiar saldos. A referência não concede acesso. Revalidar todas as dependências da seção antes de combinar o retorno com os blocos já exibidos.

Em analytics.dashboard_preferences, usar chave composta (workspace_id, user_id) UUID, revision BIGINT positiva, initial_period TEXT opcional e customized BOOLEAN obrigatório. Em dashboard_layout_items, referenciar essa chave e exigir indicator_id TEXT único no escopo, visible BOOLEAN e posição INT positiva única no escopo. Em dashboard_seen_indicators, usar chave por espaço, usuário e indicador com seen_at TIMESTAMPTZ. Preservar as marcações ao restaurar. Atualizar disposição e revisão na mesma transação.

### Verificações previstas

Alterar a ordem em um dispositivo, ler no segundo e rejeitar uma edição com versão superada. Repetir “Marcar todos como vistos” após surgir uma novidade. Conferir que a novidade posterior continua visível. Revogar o acesso entre páginas e retirar os totais afetados.

Indisponibilizar a consulta de metas e verificar que o saldo autorizado continua visível quando o usuário optar por revelar valores. Recuperar somente as metas na mesma referência. Alterar o período durante a recuperação e descartar a resposta antiga. Revogar a permissão sobre uma conta e conferir a retirada de todos os totais dependentes. Com 85% de cobertura e sem regularidade dos pagamentos, manter a nota geral indisponível.

Expirar a referência durante a repetição de uma seção. Conferir que o cliente solicita uma nova visão completa sem aproveitar totais do corte anterior. Se a sessão for revogada, ocultar também os blocos já carregados.

Na UX-22, conferir a soma ponderada de 7.500 dividida pelo peso válido de 90, exibida como 83,33. Testar cobertura de 75%, ausência de dimensão obrigatória com 85%, mudança de método, período sem obrigações vencidas e histórico com escopo alterado. Verificar que simulações não substituem observações.
