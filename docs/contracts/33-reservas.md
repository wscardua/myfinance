# PB-33 — Cobertura insuficiente de reservas

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-040](../adr/ADR-040.md) exige registrar os movimentos reais, preservar as reservas e sinalizar insuficiências por conta e moeda. A realocação virtual exige autorização e histórico. A decisão trata da assistência oferecida ao usuário quando outra conta dispõe de recursos elegíveis.

| Opção | Resolução | Consequência |
|---|---|---|
| A · Escolha manual | Mostrar o déficit e deixar o usuário escolher a conta e o valor. | Evita consultar outras contas até a escolha. Exige conferir a disponibilidade em cada uma. |
| B · Sugestão editável | Mostrar contas autorizadas na mesma moeda e sugerir quanto cada uma poderia cobrir. | Facilita a revisão. Exige revalidar o saldo e as permissões antes de confirmar. |

## Decisão aprovada · 30/12/2026

**Opção B.** Uma reserva de R$ 1.000 está vinculada à conta A. Após um débito, restam R$ 800 elegíveis. Se a conta B tiver R$ 300 livres, sugerir que R$ 200 da reserva passem a ser cobertos por B. O usuário pode ajustar ou recusar. A reserva continua em R$ 1.000 e os saldos bancários permanecem iguais aos registrados após o débito.

- Quando várias reservas compartilham a conta, mostrar a insuficiência da conta e pedir ao usuário que selecione a reserva a ajustar. Não presumir qual meta ou projeto deve ceder cobertura.
- Calcular as alternativas individualmente. Limitar a sugestão ao menor valor entre o déficit, a parcela realocável da reserva selecionada e o saldo livre elegível da outra conta na mesma moeda. Respeitar os [compromissos e sobreposições](../adr/ADR-041.md). Excluir crédito, valores em trânsito, contas arquivadas e recursos sem autorização. Não converter moedas ou executar transferências bancárias.
- Preservar vínculos com metas, projetos e compromissos. Se a mudança exigir alterar um compromisso vinculado, excluir essa parcela da sugestão. Após realocação parcial, manter o déficit restante visível.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Usar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

- PreviewReserveCoverage recebe 1 · workspace_id, 2 · account_id e 3 · reservation_id strings UUID e 4 · currency_code string e 5 · through_date CivilDate inclusiva escolhida pelo usuário conforme o [ADR-041](../adr/ADR-041.md). Exibir a data de corte junto às alternativas. Retornar 1 · preview_id string UUID, 2 · shortfall Money, 3 · alternatives lista de pares 1 · account_id string UUID e 2 · suggested_amount Money, e 4 · expires_at Timestamp. Mostrar apenas alternativas autorizadas. Uma lista vazia preserva o alerta e a escolha manual.
- ConfirmReserveReallocation recebe 1 · context [WriteContext](06-operacoes.md), 2 · preview_id e 3 · selected_account_id strings UUID e 4 · amount Money positivo até o limite apresentado para a conta selecionada. Vincular a prévia ao usuário, espaço, reserva, contas, moeda, corte e versões consultadas. Exigir confirmação explícita. Revalidar acesso, cobertura e vínculos na mesma transação. Se a prévia vencer ou a disponibilidade mudar, exigir nova revisão sem reduzir automaticamente o valor.
- Gravar as duas alterações virtuais e o histórico atomicamente. Retornar 1 · reallocation_id string UUID e 2 · remaining_shortfall Money. Aplicar a [PB-01](01-gravacoes.md) após desconexão. Em revogação de acesso, retirar dados protegidos e recusar a confirmação.

### Persistência e verificações previstas

Em financial.reserve_coverage_previews, usar id UUID primário, workspace_id, user_id, reservation_id e account_id UUID obrigatórios, moeda TEXT, corte DATE, versões das fontes e expires_at TIMESTAMPTZ indexado para descarte. Vincular a realocação confirmada às duas alocações pelo mesmo identificador de operação, preservando autoria, instante, valor NUMERIC e moeda no histórico independente da prévia.

Com R$ 300 disponíveis em B, R$ 100 reservados e R$ 120 comprometidos até o corte, dos quais R$ 40 já cobertos pela reserva em B, conferir o limite de R$ 120 livres. Para o déficit de R$ 200 em A, sugerir no máximo R$ 120. Se surgir um novo compromisso antes da confirmação, renovar a prévia.

Verificar recusa sem alteração, cobertura parcial de R$ 120 com déficit restante de R$ 80, duas confirmações concorrentes sobre os mesmos recursos e revogação da conta B. Conferir que a reserva total e os saldos bancários permanecem iguais após a realocação.

## Consulta conjunta de meta e projeto · [UX-13](../ux/13-meta-projeto.md) · 31/12/2026

Consulta independente da realocação. Planning valida o vínculo da [MD-12](../data-model/12-planejamento.md) e consulta Financial pelos contratos públicos. Aplicar os [tipos comuns](04-compatibilidade.md) e conferir sessão, espaço, meta, projeto e fontes de reserva antes de responder.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetGoalProjectProgress | 1 · workspace_id, 2 · goal_id e 3 · project_id strings UUID, 4 · reference_date CivilDate | Retornar GoalProjectProgress para a mesma data e moeda de referência. |
| GoalProjectProgress | 1 · goal e 2 · project ProgressIndicator, 3 · reference_date CivilDate, 4 · shared_reserve bool, 5 · coverage_warning string opcional | Identificar reserva comum pelo vínculo. Sinalizar separadamente insuficiência de cobertura bancária sem expor contas privadas. |
| ProgressIndicator | 1 · reference Money, 2 · reserved Money, 3 · percentage string decimal opcional, 4 · missing Money, 5 · unavailable_reason string opcional | Referência igual ao alvo ou orçamento conforme o indicador. Calcular o percentual sobre referência positiva e limitar o valor faltante ao mínimo de zero. Se faltarem dados, omitir os valores indisponíveis e indicar o motivo. |

Contar cada alocação uma única vez por indicador. Não somar a reserva compartilhada no consolidado. Em revogação, retirar a comparação e descartar respostas anteriores. Manter apenas as consultas independentes autorizadas, sem revelar a existência de um vínculo privado. A consulta não cria movimentos nem ajusta a meta.

**Verificações previstas.** Com R$ 8.000 reservados, conferir 80% de R$ 10.000 e 64% de R$ 12.500. Com R$ 10.000 reservados, a meta está completa e ainda faltam R$ 2.500 para o projeto. Alterar o orçamento para R$ 20.000 e verificar que somente a cobertura muda para 50%. Conferir também desvinculação, revogação, referência zero e reserva com cobertura insuficiente.

## Encerramento de projetos · [UX-43](../ux/43-encerramento-projetos.md) aprovada em 31/12/2026

Chamadas de Planning no desktop autenticado. Campos obrigatórios salvo indicação contrária. Financial fornece os saldos e compromissos autorizados. Separar a conclusão das atividades de qualquer liberação ou realocação de reservas.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewProjectCompletion | 1 · workspace_id e 2 · project_id strings UUID, 3 · expected_version int64 positiva | Exigir projeto ativo, titular vigente e permissão atual. Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp e 3 · status ProjectActivityStatus. |
| ConfirmProjectCompletion | 1 · context [WriteContext](06-operacoes.md), 2 · preview_id string UUID | Exigir confirmação do titular que revisou. Retornar 1 · project_id string UUID, 2 · version int64 positiva e 3 · completed_at Timestamp. |
| GetProjectActivityStatus | 1 · workspace_id e 2 · project_id strings UUID | Consultar o estado autorizado inclusive após novas liquidações. Não exigir permissão de encerramento para a consulta autorizada. |
| ProjectActivityStatus | 1 · completed_at Timestamp opcional, 2 · coverage enum, 3 · financial_status enum, 4 · balances lista de ProjectAmounts, 5 · due_items lista de ProjectDueItem, 6 · goal_ids lista de UUID autorizados, 7 · known_at Timestamp | Exibir “Atividades concluídas” separadamente das pendências. Omitir recursos, contagens e diferenças que permitam inferir dados restritos. |
| ProjectAmounts | 1 · budget, 2 · recognized, 3 · outstanding e 4 · reserved Money opcionais | Agrupar por moeda. Distinguir ausência de zero. Não deduzir a reserva da dívida. |
| ProjectDueItem | 1 · due_on CivilDate, 2 · remaining Money | Mostrar apenas vencimentos autorizados com residual positivo. Não duplicar parcelas já representadas na fatura. |

- Recusar encerramento por editor ou com [titularidade pendente](../adr/ADR-185.md). Revalidar identidade, vínculo, prazo, versões e impacto na confirmação. Se houver conflito, interromper e renovar a prévia sem revelar dados inacessíveis. Um recurso privado não deve ser identificado por mensagens de erro.
- Usar a [MD-12](../data-model/12-planejamento.md) e a [PB-01](01-gravacoes.md). Uma repetição autorizada recupera o recibo sem emitir outro evento. Invalidar gravações de planejamento que dependam da versão ativa anterior.
- Se houver obrigações autorizadas em aberto, indicar pendência. Se a cobertura não permitir concluir, indicar situação indisponível. Somente com cobertura completa e sem residual informar ausência de pendências. Revalidar o acesso na consulta e na entrega de [avisos](37-alertas.md).
- Não executar pagamentos, movimentar reservas, encerrar metas ou apagar o histórico. Manter as parcelas na [projeção](13-projecoes.md) e reconhecer pagamentos posteriores como liquidações. A conclusão, isoladamente, não altera o saldo livre.
- Verificar duas parcelas de R$ 300 e reserva de R$ 200. O encerramento mantém R$ 600 pendentes. Após uma liquidação de R$ 300, restam R$ 300 sem reabertura. Testar recebimento de evento repetido, troca de titular antes da confirmação, perda de acesso e prévia vencida.
