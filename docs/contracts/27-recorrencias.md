# PB-27 — Alterações programadas em recorrências

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 07](../features/FEATURE-07.md) permite alterar uma ocorrência ou as futuras. O [ADR-026](../adr/ADR-026.md) exige identificar cada ocorrência pela posição original da série, preservar exceções confirmadas e mostrar conflitos com compromissos vinculados. Falta definir o alcance de uma mudança quando outra versão da regra já tem início programado.

| Opção | Alcance | Consequência |
|---|---|---|
| A · Substituir a programação futura | Mostrar as versões posteriores e exigir confirmação explícita para substituí-las a partir da posição escolhida. | Facilita uma revisão geral. Um reajuste já combinado pode precisar ser cadastrado novamente. |
| B · Preservar a próxima mudança | Aplicar a nova regra até a posição anterior à próxima versão programada. Manter as versões seguintes. | Preserva reajustes anteriores. Para alterar também o período seguinte, o usuário precisa revisar a respectiva versão. |

## Decisão aprovada · 30/12/2026

**Opção B.** Uma mensalidade de R$ 100 tem reajuste para R$ 130 em julho. Ao definir R$ 115 a partir de abril, mostrar “R$ 115 de abril a junho, R$ 130 a partir de julho”. Sem versão posterior, respeitar o término da série, se houver. Uma alteração individual continua sendo uma exceção.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Aplicar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária. O recorte inicial cobre mudanças de valor fixo na moeda da série.

- PreviewRecurringAmount recebe 1 · workspace_id e 2 · series_id strings UUID, 3 · position int64 positiva, 4 · amount Money e 5 · precondition [EditPrecondition](02-conflitos.md). Exigir valor positivo e posição válida. Usar a posição original mesmo se o vencimento tiver mudado conforme o [calendário da série](../business-rules/01-nucleo-financeiro.md).
- Retornar 1 · preview_id string UUID, 2 · start_position int64 inclusiva, 3 · next_position int64 opcional exclusiva, 4 · next_amount Money opcional quando a próxima versão tiver valor fixo, 5 · expires_at Timestamp e 6 · warnings lista de códigos. Se já existir versão na posição inicial, mostrar sua substituição e procurar a próxima posição estritamente posterior. Respeitar o fim da série. Indicar exceções preservadas e impedir a confirmação de conflitos não resolvidos.
- ConfirmRecurringAmount recebe 1 · context [WriteContext](06-operacoes.md) e 2 · preview_id string UUID. Revalidar usuário, workspace, recursos, versão da série e limites do intervalo. Se uma nova versão surgir no intervalo ou a prévia vencer, devolver FAILED_PRECONDITION e pedir nova revisão. Proteger dados após revogação. Retornar 1 · series_id string UUID e 2 · version int64 positiva. Aplicar a [PB-01](01-gravacoes.md) após perda de resposta.
- Atualizar a regra e as previsões materializadas elegíveis em uma transação. Preservar fatos contabilizados, exceções, cancelamentos e compromissos confirmados. Planning aplica os mesmos limites à projeção virtual. Automation revalida o acesso e a versão ao repor a janela. Nunca gerar baixa por mudança da previsão.

### Pausa e encerramento · [UX-10](../ux/10-recorrencias.md) · 31/12/2026

Aplicar a séries de valores fixos e estimados. Reutilizar a posição original da ocorrência, mesmo se o vencimento exibido tiver sido ajustado.

| Mensagem ou método | Campos | Regra |
|---|---|---|
| PreviewRecurringScheduleChange | 1 · workspace_id e 2 · series_id strings UUID, 3 · precondition EditPrecondition, 4 · action enum, 5 · start_position int64 positiva, 6 · resume_position int64 opcional | PAUSE inclui o início e exclui a posição de retorno, obrigatória, posterior e válida na série. END exige ausência de retorno. Recusar ação indefinida. |
| ScheduleChangePreview | 1 · preview_id string UUID, 2 · action enum, 3 · start_position int64, 4 · resume_position int64 opcional, 5 · next_due CivilDate opcional, 6 · affected_count int64 opcional, 7 · warnings repeated string, 8 · expires_at Timestamp, 9 · can_confirm bool | Exibir o intervalo, a primeira previsão elegível, os compromissos preservados e os conflitos autorizados. Omitir contagem sem limite finito e data sem próxima previsão. Bloquear conflitos não resolvidos. |
| ConfirmRecurringScheduleChange | 1 · context WriteContext, 2 · preview_id string UUID | Exigir prévia do mesmo método, titular, espaço e série. Revalidar permissões, versão, dependências e validade. Retornar 1 · series_id string UUID e 2 · version int64 positiva. |

Usar a [PB-01](01-gravacoes.md) para repetição e perda de resposta. Na mesma transação, versionar a série e retirar somente previsões simples atingidas. Preservar fatos, exceções confirmadas, cancelamentos individuais e compromissos assumidos. Não gerar baixas. Planning exclui as mesmas posições e Automation revalida autorização e versão antes da reposição. O retorno não repõe parcelas suspensas nem desloca a regra de calendário.

### Criação e vínculo histórico · [UX-35](../ux/35-criacao-recorrencias.md) aprovada em 31/12/2026

Financial apresenta uma prévia sem efeitos financeiros. Derivar usuário da sessão e revalidar acesso à série, ao espaço e a cada operação, inclusive em retomadas e recálculos. A série pode começar sem histórico.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| RecurrenceHistoryLink | 1 · operation_id string UUID, 2 · operation_version int64 positiva, 3 · original_due CivilDate | Identificar a operação e a posição histórica pela data original antes de ajustes de calendário. |
| PreviewRecurringSeries | 1 · workspace_id string UUID, 2 · kind enum de receita ou despesa, 3 · first_forecast CivilDate, 4 · frequency enum, 5 · interval int32 positivo, 6 · weekend_policy enum, 7 · currency string, 8 · value_mode enum, 9 · amount Money opcional, 10 · end_on CivilDate opcional, 11 · history lista de RecurrenceHistoryLink | Validar o calendário da [RN-01.01](../business-rules/01-nucleo-financeiro.md), término e moeda. Aceitar valor fixo, estimativa manual ou histórico para despesa variável. Exigir valor positivo nos modos fixo e manual. |
| PreviewRecurringHistoryChange | 1 · workspace_id e 2 · series_id strings UUID, 3 · expected_version int64 positiva, 4 · remove_ids lista de UUID de vínculos, 5 · additions lista de RecurrenceHistoryLink, 6 · manual_estimate Money opcional | Remover ou substituir apenas vínculos explicitamente revisados. Mostrar a consequência nas previsões sem alterar a operação original. |
| RecurringSeriesPreview | 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · next_dates lista de CivilDate, 4 · selected lista de RecurrenceHistoryLink, 5 · minimum, 6 · probable e 7 · maximum Money opcionais, 8 · manual_required bool, 9 · can_confirm bool | Mostrar datas, valores autorizados e impacto da seleção. Sem estimativa suficiente, solicitar valor manual. Não retornar faixa histórica incompleta. |
| ConfirmRecurringSeries e ConfirmRecurringHistoryChange | 1 · context WriteContext, 2 · preview_id string UUID | Vincular a prévia à ação, usuário e espaço. Retornar 1 · series_id string UUID e 2 · version int64 positiva. |

- Selecionar operações pela consulta autorizada de lançamentos. Não pré-marcar resultados. Exigir mesma natureza, moeda, período compatível e posição anterior à primeira previsão. Verificar associações existentes, inclusive ocorrências geradas por outra série. Não decidir por coincidência de valor ou data.
- Na prévia, simular somente os vínculos selecionados. Para a [RN-02.02](../business-rules/02-planejamento.md), usar as três últimas ocorrências distintas, comparáveis, autorizadas e integralmente liquidadas. Contar uma ocorrência com várias baixas apenas uma vez. Antes da confirmação, nenhum candidato altera o histórico vigente. Na criação sem amostra suficiente, oferecer nova prévia com estimativa manual.
- Na confirmação, validar titularidade da prévia, prazo, versões, elegibilidade e autorização novamente. Se o conjunto ou o impacto mudar, exigir nova revisão. Gravar série, regra, vínculos, intenção e evento na mesma transação. Repetir a intenção segundo a [PB-01](01-gravacoes.md). Rejeitar disputa pelo mesmo lançamento sem gravar parte da série.
- A primeira posição prevista não muda ao vincular ou desvincular histórico. Não criar baixas, reabrir períodos, modificar valores liquidados ou projetar lacunas anteriores. Ao corrigir um vínculo, preservar o original e recalcular previsões dependentes, respeitando exceções e valores manuais. Uma perda de acesso invalida o uso do dado também nas projeções derivadas.

### Persistência e verificações previstas

Em financial.recurrence_creation_previews, registrar id UUID primário, workspace_id e user_id UUID, método, regra proposta, referências e versões selecionadas, resultado e expires_at TIMESTAMPTZ indexado. Série e versão obrigatórias apenas para correção. Descartar prévias expiradas. Em financial.recurrence_history_links, registrar id UUID primário, workspace_id, series_id e operation_id UUID, original_due DATE, versão positiva BIGINT, created_at TIMESTAMPTZ e ended_at TIMESTAMPTZ opcional. Usar referências compostas por espaço, unicidade ativa por operação e índice por série e posição lógica. Encerrar o vínculo anterior ao corrigir, preservando a trilha.

Conferir R$ 120, R$ 150 e R$ 180 com mínimo, média e máximo de R$ 120, R$ 150 e R$ 180. Com duas ocorrências elegíveis pedir valor manual. Testar vínculo concorrente, pagamento parcial, lacuna histórica, perda de autorização e repetição após desconexão.

Em financial.recurrence_rule_versions, guardar workspace_id e series_id UUID, start_position e revision BIGINT positivos, amount NUMERIC e currency_code TEXT para valor fixo. Chave por espaço, série, posição e revisão. Preservar revisões anteriores e indexar a busca da próxima posição vigente. Em financial.recurrence_previews, usar id UUID primário, usuário, espaço, série e versão obrigatórios, posição inicial, limite exclusivo opcional, valor proposto e expires_at TIMESTAMPTZ indexado para descarte.

Testar R$ 115 de abril a junho com exceção confirmada de R$ 80 em maio e reajuste de R$ 130 em julho. Conferir a sequência R$ 115, R$ 80, R$ 115 e R$ 130 antes e depois da reposição da janela. Inserir uma mudança em junho entre prévia e confirmação e exigir nova revisão. Repetir a reposição da janela e conferir uma única ocorrência por posição, inclusive quando a próxima versão estiver além da janela materializada.

Na UX-10, distinguir o método em recurrence_previews e exigir valor proposto apenas para edições de valor. Para a programação, guardar ação e limites revisados. Em financial.recurrence_schedule_changes, manter workspace_id e series_id UUID vinculados à série, revision e start_position BIGINT positivos, action TEXT e resume_position BIGINT apenas para PAUSE. Aplicar as restrições do pedido e chave por espaço, série e revisão. Indexar por espaço, série e posição inicial. Preservar o histórico e vincular a confirmação à intenção.

Verificar pausa de janeiro e fevereiro com reajuste em fevereiro. Março deve voltar uma única vez pelo valor reajustado. Em outro cenário, preservar compromisso confirmado em janeiro, exceção confirmada em fevereiro e cancelamento individual em março. Nesse caso distinguir o retorno da regra em março da próxima previsão elegível em abril. Testar fim de série, encerramento sem retorno, reposição concorrente e acesso revogado.
