# PB-27 — Alterações programadas em recorrências

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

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

### Persistência e verificações previstas

Em financial.recurrence_rule_versions, guardar workspace_id e series_id UUID, start_position e revision BIGINT positivos, amount NUMERIC e currency_code TEXT para valor fixo. Chave por espaço, série, posição e revisão. Preservar revisões anteriores e indexar a busca da próxima posição vigente. Em financial.recurrence_previews, usar id UUID primário, usuário, espaço, série e versão obrigatórios, posição inicial, limite exclusivo opcional, valor proposto e expires_at TIMESTAMPTZ indexado para descarte.

Testar R$ 115 de abril a junho com exceção confirmada de R$ 80 em maio e reajuste de R$ 130 em julho. Conferir a sequência R$ 115, R$ 80, R$ 115 e R$ 130 antes e depois da reposição da janela. Inserir uma mudança em junho entre prévia e confirmação e exigir nova revisão. Repetir a reposição da janela e conferir uma única ocorrência por posição, inclusive quando a próxima versão estiver além da janela materializada.

Na UX-10, distinguir o método em recurrence_previews e exigir valor proposto apenas para edições de valor. Para a programação, guardar ação e limites revisados. Em financial.recurrence_schedule_changes, manter workspace_id e series_id UUID vinculados à série, revision e start_position BIGINT positivos, action TEXT e resume_position BIGINT apenas para PAUSE. Aplicar as restrições do pedido e chave por espaço, série e revisão. Indexar por espaço, série e posição inicial. Preservar o histórico e vincular a confirmação à intenção.

Verificar pausa de janeiro e fevereiro com reajuste em fevereiro. Março deve voltar uma única vez pelo valor reajustado. Em outro cenário, preservar compromisso confirmado em janeiro, exceção confirmada em fevereiro e cancelamento individual em março. Nesse caso distinguir o retorno da regra em março da próxima previsão elegível em abril. Testar fim de série, encerramento sem retorno, reposição concorrente e acesso revogado.
