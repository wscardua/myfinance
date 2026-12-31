# PB-33 — Cobertura insuficiente de reservas

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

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
