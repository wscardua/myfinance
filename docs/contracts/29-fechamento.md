# PB-29 — Fechamento de conta com pendências

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-042](../adr/ADR-042.md) permite proteger os movimentos de uma conta até uma data inclusiva. Reabrir exige autorização, justificativa e histórico. O fechamento de faturas é independente. A decisão trata das pendências conhecidas no momento de avançar o corte.

| Opção | Regra | Consequência |
|---|---|---|
| A · Resolver todas as pendências | Exigir resolução de todas as pendências identificadas na conferência do período. | Simplifica o critério. Um comprovante sem vínculo pode atrasar o fechamento de movimentos já conferidos. |
| B · Distinguir o impacto | Bloquear pendências que possam mudar o saldo do período ou cujo impacto seja incerto. Mostrar avisos sobre as demais antes da confirmação. | Permite concluir a conferência financeira com pendências documentais. Exige avaliar o impacto no servidor. |

## Decisão aprovada · 30/12/2026

**Opção B.** Um crédito ainda sem saída confirmada na [PB-28](28-transferencias.md) bloqueia o fechamento da conta de destino se entrar no período. Um comprovante ainda por anexar a um movimento já conferido gera aviso quando o vínculo for apenas documental. Manter o aviso visível até a resolução. Uma previsão isolada ou a ausência de extrato de uma transferência já confirmada não constitui, por si só, divergência financeira.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Aplicar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

- PreviewAccountClose recebe 1 · workspace_id e 2 · account_id strings UUID, 3 · through_date CivilDate inclusiva. Exigir permissão de fechamento e avanço do corte. Considerar os efeitos conhecidos na conta até a data solicitada. Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · allowed bool e 4 · issues lista de avisos e bloqueios com 1 · severity enum e 2 · reason enum. Se a análise for incompleta, bloquear sem revelar recursos privados.
- ConfirmAccountClose recebe 1 · context [WriteContext](06-operacoes.md) e 2 · preview_id string UUID após exibir os avisos. Vincular a prévia a usuário, espaço, conta, corte anterior, nova data e versões das dependências. Revalidar na gravação e coordenar com lançamentos e importações concorrentes. Se o conjunto mudar ou a prévia expirar, retornar FAILED_PRECONDITION e renovar a revisão. Recusar acesso revogado sem expor pendências.
- Retornar 1 · account_id string UUID, 2 · closed_through CivilDate e 3 · version int64 positiva. Recuperar o recibo pela [PB-01](01-gravacoes.md) após desconexão. Não alterar saldos, conciliar automaticamente ou fechar outra conta. Uma evidência posterior que exija alteração financeira retroativa fica pendente até a reabertura autorizada.

### Reabertura conforme o ADR-042

ReopenAccountPeriod recebe 1 · context WriteContext, 2 · account_id string UUID, 3 · precondition [EditPrecondition](02-conflitos.md), 4 · new_cutoff CivilDate ou 5 · reopen_all bool verdadeiro em seleção exclusiva e 6 · reason string obrigatória com justificativa não vazia. Mostrar o intervalo que será reaberto antes da confirmação. Exigir recuo do corte e autorização específica. Atualizar o corte, a versão e o histórico na mesma transação. Retornar 1 · account_id string UUID, 2 · closed_through CivilDate ausente se tudo estiver aberto e 3 · version int64 positiva. Reabrir não efetiva lançamentos pendentes.

### Persistência e verificações previstas

Em financial.accounts, manter closed_through DATE opcional e a versão da [MD-05](../data-model/05-contas.md). Registrar cada mudança em financial.account_closure_history com chave por workspace, conta e versão, cortes anterior e novo opcionais, autor UUID, instante TIMESTAMPTZ e justificativa obrigatória na reabertura. Em financial.account_closure_previews, usar id UUID primário, referências ao espaço, usuário e conta, corte solicitado e versões consultadas. Indexar expires_at TIMESTAMPTZ para descarte.

Conferir bloqueio por crédito pendente, aviso por comprovante ausente e nova revisão após importação entre prévia e confirmação. Repetir a confirmação após perda de resposta e verificar um único registro histórico. Tentar lançar uma transferência com somente uma ponta fechada e conferir a recusa integral.
