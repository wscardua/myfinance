# PB-13 — Fluxo de caixa e comparação de cenários

**Opção B aprovada** · v1.7 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 13](../features/FEATURE-13.md) abre o fluxo com o realizado e o cenário provável. O usuário pode acrescentar o otimista e o pessimista conforme o [ADR-242](../adr/ADR-242.md). Planning calcula projeções e indicadores no servidor com os fatos fornecidos por Financial. A decisão trata de quando calcular e transmitir os cenários opcionais.

| Opção | Entrega | Consequência |
|---|---|---|
| A · Três cenários na abertura | Calcular e entregar provável, otimista e pessimista juntos. | A comparação aparece sem outra chamada. Mesmo quem usa apenas o provável recebe as três séries. |
| B · Cenários sob demanda | Entregar o provável com o realizado e consultar os demais quando selecionados, mantendo a mesma base. | Reduz o trabalho inicial quando só o provável é usado. A primeira inclusão de um cenário exige outra consulta e controle das versões. |

## Decisão aprovada · 30/12/2026

**Opção B.** Entregar o realizado e o provável na abertura. Calcular o otimista e o pessimista sob demanda. Fixar na primeira consulta o período, a moeda, os filtros, o [corte de conhecimento](../adr/ADR-019.md), as fontes autorizadas e a versão do método. Ao acrescentar um cenário, manter os mesmos fatos de partida. Se a base ficar indisponível, solicitar a atualização conjunta dos cenários selecionados antes de comparar.

### Contratos aprovados

Chamadas unárias de Planning. Usar os [tipos comuns](04-compatibilidade.md) e revalidar sessão, workspace e recursos a cada leitura. Campos obrigatórios salvo indicação contrária.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetCashFlow | 1 · workspace_id string UUID, 2 · start e 3 · end CivilDate, 4 · currency string, 5 · account_ids repeated string UUID, 6 · scenarios repeated enum | Período inclusivo no fuso financeiro do workspace. Exigir contas autorizadas e cenários distintos. Incluir o provável na abertura. |
| CashFlowResult | 1 · projection_id string UUID, 2 · known_at Timestamp, 3 · actual repeated BalancePoint, 4 · forecasts repeated ScenarioSeries | Identificar uma base comum. Entregar o histórico realizado uma única vez. |
| GetAdditionalScenario | 1 · workspace_id e 2 · projection_id strings UUID, 3 · scenario enum | Retornar ScenarioSeries para a mesma base. Ignorar respostas de seleções anteriores. |
| ScenarioSeries | 1 · scenario enum, 2 · points repeated BalancePoint, 3 · first_deficit CivilDate opcional, 4 · minimum BalancePoint opcional, 5 · coverage enum | Distinguir provável, otimista e pessimista. Identificar indisponibilidade. Calcular indicadores por cenário no período completo. |
| BalancePoint | 1 · date CivilDate, 2 · balance Money opcional, 3 · unavailable_reason string condicional | Saldo zero é válido. Se faltar valor, indicar o motivo. |
| GetBalanceComposition | 1 · workspace_id e 2 · projection_id strings UUID, 3 · scenario enum, 4 · date CivilDate | Consultar a [composição](../adr/ADR-244.md) de um ponto projetado da mesma base. |
| BalanceComposition | 1 · opening Money, 2 · inflows Money, 3 · outflows Money, 4 · projected Money, 5 · components repeated ProjectionComponent | Usar totais calculados por Planning. Não somar cenários nem reconstruir saldos no cliente. |
| ProjectionComponent | 1 · kind enum, 2 · direction enum, 3 · amount Money, 4 · effective_date CivilDate opcional, 5 · included bool | Separar compromisso, estimativa e residual vencido. Identificar itens exibidos fora do saldo. |

- Aplicar [RN-02.01 e RN-02.02](../business-rules/02-planejamento.md). Em cada cenário, substituir a estimativa coberta pelo compromisso e projetar somente o residual. Preservar a separação entre fatos, previsões e hipóteses.
- Fornecer a série completa para a tabela acessível. A [redução visual](../adr/ADR-359.md) afeta apenas o desenho. Ampliar um trecho preserva os [indicadores de déficit](../adr/ADR-243.md). Aplicar um novo período ou mudar filtros inicia outra consulta com os cenários selecionados. Descartar respostas tardias da base anterior, inclusive do painel de composição.
- Em falha transitória ao adicionar um cenário, manter as séries ainda válidas e permitir nova consulta. Se a referência expirar, devolver FAILED_PRECONDITION com PROJECTION_EXPIRED. Em revogação, retirar os resultados afetados imediatamente, inclusive totais e composições.
- Para [simulações salvas](../data-model/11-simulacoes.md), consultar a revisão escolhida com autorização atual. Recalcular somente a pedido e preservar a versão anterior. Não incorporar silenciosamente hipóteses ao fluxo principal. Uma [antecipação simulada](12-antecipacao.md) só altera o cronograma financeiro após confirmação própria.

### Simulação de compra · [UX-11](../ux/11-simulacao.md) · 31/12/2026

| Mensagem ou RPC | Campos numerados | Regra |
|---|---|---|
| ComparePurchaseOptions | 1 · workspace_id e 2 · projection_id strings UUID, 3 · scenario enum, 4 · upfront PurchasePayment, 5 · installments repeated PurchasePayment | Retornar PurchaseComparison. Exigir uma base autorizada, um cenário disponível e cronograma completo na moeda da projeção. |
| PurchasePayment | 1 · due_on CivilDate, 2 · amount Money | Valor positivo, data de saída projetada e precisão da moeda. Admitir parcelas após o período. |
| PurchaseComparison | 1 · baseline, 2 · upfront e 3 · financed do tipo PurchaseOutcome, 4 · cost_difference Money | Calcular a diferença como custo parcelado menos custo à vista. Manter sinal e identificar o cenário de referência. |
| PurchaseOutcome | 1 · total_cost Money, 2 · monthly repeated BalancePoint, 3 · daily ScenarioSeries, 4 · outside_count int32, 5 · outside_amount Money | Informar custo completo e parcela do custo fora do período. Usar custo zero para a base sem compra. Identificar a data efetiva de cada fechamento, inclusive em mês parcial. |

Planning aplica as saídas cumulativas de cada hipótese separadamente à série de referência no horizonte projetado. Exigir que a compra comece no intervalo projetado. Não alterar o realizado. Parcelas posteriores entram apenas no custo completo e nos indicadores fora do período. Apurar primeiro déficit e mínimo sobre todos os dias disponíveis de cada alternativa. Sinalizar cobertura incompleta e evitar concluir que não houve déficit quando faltarem dados. Se a referência expirar, renovar as três alternativas em conjunto. A consulta não cria movimentos, faturas ou versões salvas.

### Nova simulação com hipóteses autorizadas · [UX-42](../ux/42-simulacoes-salvas.md) aprovada em 31/12/2026

Planning deriva a identidade da sessão e verifica a autorização atual sobre espaço, simulação, revisão e fontes pelos contratos dos domínios responsáveis. Aplicar a [MD-11](../data-model/11-simulacoes.md). As chamadas abaixo não alteram a revisão original.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewSimulationReuse | 1 · workspace_id e 2 · simulation_id strings UUID, 3 · revision int64 positiva | Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp e 3 · inputs lista de ReusableInput. Não retornar fontes antigas, contagens ocultas, nomes, saldos ou diferenças. |
| ReusableInput | 1 · kind enum, 2 · field_code string, 3 · value string, 4 · unit string opcional | Somente campos previstos no esquema da hipótese. Validar tipo, unidade, origem e dependências de cada valor. Decimais exatos em formato canônico. |
| CalculateReusedSimulation | 1 · workspace_id e 2 · preview_id strings UUID, 3 · projection_id string UUID, 4 · inputs lista de ReusableInput | Exigir pedido explícito e nova base de fontes selecionadas. Retornar 1 · calculation_id string UUID, 2 · reference_date CivilDate, 3 · coverage enum, 4 · inputs lista validada e 5 · scenarios lista de ScenarioSeries autorizadas. |
| SaveReusedSimulation | 1 · context [WriteContext](06-operacoes.md), 2 · calculation_id string UUID, 3 · name string | Exigir ação separada, nome novo informado e cálculo válido do solicitante. Retornar 1 · simulation_id string UUID e 2 · revision int64 positiva da nova simulação. |

- Projetar a resposta no servidor antes de transmitir. Verificar cada hipótese e seu contexto. Se uma parte necessária estiver restrita, omitir o conjunto dependente. Não revelar existência, identificadores ou motivos específicos de fontes ocultas. Oferecer criação em branco quando faltar hipótese segura. Se o próprio recurso estiver bloqueado, não devolver prévia nem indicar sua existência.
- Vincular prévia e cálculo ao usuário, espaço, revisão, esquema, permissões e prazo. Não reutilizar a referência de projeção antiga. Revalidar também antes de exibir, calcular ou salvar, inclusive após reconexão. Recusar referências expiradas ou alteradas e pedir nova revisão autorizada. Descartar respostas tardias. Não interpretar dados indisponíveis como zero.
- Calcular somente a nova projeção. Não comparar com o resultado restrito, nem em gráficos, explicações, totais ou exportações. Ao salvar, gravar a nova simulação e os componentes da revisão inicial atomicamente com o recibo da [PB-01](01-gravacoes.md). Repetir a intenção não duplica a simulação. Não criar movimentações ou compromissos.
- Conferir compra hipotética independente de R$ 800, valor calculado como fração de saldo restrito, campo sem origem, perda de acesso à própria simulação, revogação após prévia e repetição após desconexão. Só o valor independente e ainda autorizado pode ser reaproveitado.

### Correspondência física aprovada

Manter em planning.projection_contexts uma referência temporária à base consultada com id UUID primário, workspace_id e author_id UUID, período DATE, moeda TEXT, known_at e expires_at TIMESTAMPTZ e versão do método TEXT obrigatórios. Garantir unicidade de (workspace_id, id). Vincular filtros e identificadores das versões das fontes autorizadas. Indexar o vencimento para descarte. Não duplicar lançamentos nem criar uma simulação salva ao abrir o gráfico. Medir tempo de abertura, tempo para acrescentar cenários e custo de manter a referência conforme [L13](../architecture/GAPS.md).

Na [UX-35](../ux/35-criacao-recorrencias.md), usar a faixa autorizada de Financial para despesas variáveis a partir da primeira previsão. Não projetar novamente os pagamentos usados no histórico. Se um vínculo for corrigido ou perder autorização, revalidar os dados derivados e invalidar previsões dependentes até o recálculo. Sem faixa válida, respeitar o valor manual ou sinalizar a pendência.

Conforme a [PB-27](27-recorrencias.md), usar a próxima versão programada para delimitar cada valor fixo, mesmo além da janela materializada. Preservar exceções e a posição original quando o vencimento mudar.

Na [UX-34](../ux/34-primeira-fatura.md), mostrar o impacto hipotético por vencimento antes da confirmação. Em revisão, substituir a previsão anterior pela proposta apenas na comparação. Usar a diferença por ciclo sem somar o total da compra às parcelas. Não incluir hipóteses na projeção vigente. Indicar vencimentos desconhecidos sem preencher lacunas com zero.

Aplicar a [PB-30](30-parcelamentos.md) às estimativas aceitas de compras importadas em andamento. Contar cada posição uma vez. Na atualização da projeção, substituir a previsão pela cobrança vinculada, já considerada no residual da fatura. Preservar o corte de consultas anteriores.

### Verificações previstas

Com despesas comparáveis de R$ 180, R$ 210 e R$ 270, conferir a estimativa provável de R$ 220. Registrar uma cobrança de R$ 230 após a consulta. Ao adicionar otimista e pessimista na base anterior, conferir R$ 180 e R$ 270 e identificar o instante de referência. Ao atualizar, substituir as três estimativas por R$ 230. Após uma baixa de R$ 80, verificar o residual de R$ 150 nos três cenários atualizados e a saída realizada de R$ 80 uma única vez.

Ampliar visualmente uma semana e verificar que o indicador de déficit ainda cobre o período original. Aplicar a semana como filtro e conferir a atualização dos indicadores. Revogar o acesso a uma conta e bloquear os resultados que dependem dela, mesmo com a referência ainda válida.

Na UX-11, conferir a base de R$ 1.000, R$ 1.500 e R$ 2.000 de janeiro a março. À vista por R$ 1.200 em janeiro, esperar −R$ 200, R$ 300 e R$ 800. Com três parcelas de R$ 420 a partir de janeiro, esperar R$ 580, R$ 660 e R$ 740. Encerrar o período em fevereiro e manter custo de R$ 1.260 com uma parcela de R$ 420 fora do período. Verificar um déficit intermediário mesmo com fechamento positivo.
