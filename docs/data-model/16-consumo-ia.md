# MD-16 — Consumo e saldo das cotas de IA

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [RN-05.01](../business-rules/05-administracao-governanca.md) exige margem diária e mensal simultânea por usuário, finalidade e workspace. O [ADR-061](../adr/ADR-061.md) exige reserva prévia por tentativa em uma transação curta, encerrada antes da chamada externa. O [ADR-062](../adr/ADR-062.md) disciplina a conciliação de consumo desconhecido. Os dois modelos preservam essas regras, os [limites por tarefa](../adr/ADR-063.md) e o orçamento separado das avaliações.

## Decisão estrutural

| Opção | Como verificar a margem antes da chamada | Consequência |
|---|---|---|
| A · Somar o histórico | Serializar a verificação de cada cota e somar o consumo e as reservas do período a cada pedido. | Menos dados derivados, mas a consulta percorre mais registros conforme o uso cresce. |
| B · Manter totais por período | Atualizar o consumo apurado e o valor reservado de cada cota na mesma transação dos registros da tentativa. | Permite consultar os totais diretamente. Exige controlar a concorrência e conferir os totais com o histórico. |

## Decisão aprovada · 30/12/2026

**Opção B.** Atualizar os totais de cada cota diária e mensal na mesma transação dos registros da tentativa. Manter o histórico por tentativa como fonte de conferência e reconstrução. Calcular o disponível subtraindo do limite o consumo confirmado e as reservas pendentes. Uma tentativa afeta todos os limites aplicáveis, mas seu custo entra apenas uma vez no relatório de gastos.

### Recorte físico aprovado

Administration mantém as políticas de cotas. Intelligence registra tentativas e controla o consumo pelos [contratos públicos](../architecture/REVIEW.md). Aplicar as [chaves por workspace](01-chaves.md) ao uso privado e a [precisão decimal](06-precisao.md) aos custos, preservando a moeda. Separar o escopo operacional das avaliações. Não registrar conteúdo de conversas, documentos ou credenciais nessa trilha.

| Tabela | Dados e integridade |
|---|---|
| administration.quotas | Identificar limite, escopo, finalidade, periodicidade, moeda e valor. Referenciar a [versão da política e sua ativação](20-configuracoes.md) sem duplicar a vigência. Trocar a configuração não zera o uso do período. |
| intelligence.llm_usage | Uma linha por tentativa, identificada unicamente dentro da execução. Identificar usuário, workspace e finalidade nas chamadas de uso privado. Registrar provedor, modelo, revisão disponível, tarefa, versões de prompt e preço, estimativa, custo apurado quando conhecido, tokens disponíveis por tipo, latência, estado e código de erro. |
| intelligence.quota_periods | Uma linha por cota e período UTC, com início, fim exclusivo, consumo apurado, reserva pendente e versão. Impedir duplicidade por escopo, cota e início. |
| intelligence.usage_reservations | Referenciar a tentativa e cada período afetado. Exigir uma única reserva por par e indexar pendências por período. |
| intelligence.usage_adjustments | Preservar ajustes por tentativa com evidência, motivo, instante, responsável e valores anterior e posterior. Reprocessar a mesma confirmação não reaplica o ajuste. |

- Verificar todos os períodos em ordem estável na mesma transação. Se faltar margem em qualquer limite, não reservar parcialmente nem enviar a chamada. Preservar as funções manuais e determinísticas.
- Substituir a reserva pelo custo confirmado em todos os períodos de origem. Registrar integralmente eventuais excedentes. Um timeout mantém a pendência quando houver possibilidade de cobrança. Uma nova chamada cobrável exige outra tentativa.
- Reconciliar os totais com o histórico sem perder atualizações concorrentes. Medir tempos de espera e vazão conforme [L13](../architecture/GAPS.md). Os valores das cotas permanecem sujeitos a [L15](../architecture/GAPS.md).

**Ativação conjunta · [PB-39](../contracts/39-ativacao.md).** Cada nova tentativa usa um conjunto coerente de rota e cotas vigentes. Preservar o consumo e as reservas do período também em reversões. Se faltar margem, bloquear novas reservas.

### Margem para pedidos diretos · [UX-30](../ux/30-cotas-ia.md) aprovada em 31/12/2026

Em intelligence.llm_usage, gravar a origem validada pelo servidor por tentativa. Distinguir pedido direto e automação opcional nas cotas compartilhadas. Manter a origem da intenção autorizada quando o processamento passar a um worker. Não aceitar prioridade indicada pelo modelo ou cliente. Uma rotina agendada pelo usuário continua automática. Impedir admissão com origem indeterminada.

Em intelligence.quota_periods, manter automatic_spent e automatic_reserved NUMERIC obrigatórios não negativos, na mesma moeda e precisão dos totais. Cada parcela está incluída no respectivo total. Reconstruir pelos registros das tentativas. Não somar subtotais ao gasto geral.

1. Em cada período UTC aplicável, calcular o saldo geral descontando consumo e reservas pendentes. Para automação opcional, descontar do teto automático o consumo e as reservas dessa origem e usar o menor dos dois saldos. Aplicar piso zero. Uma suspensão impede a chamada mesmo se a estimativa for zero.
2. Verificar a estimativa em todos os períodos e escopos na mesma transação. Revalidar as versões e reservar em todos ou em nenhum. Uma disputa pela última margem admite apenas as tentativas que couberem. Preservar consumo anterior quando o teto diminuir.
3. Substituir a reserva pelo custo apurado nos períodos de origem, ajustando simultaneamente o subtotal se a tentativa for automática. Repetir a conciliação não duplica o gasto. Com resposta incerta, manter a reserva. Nova tentativa cobrável requer outra admissão.

### Verificações previstas

Com 10 unidades diárias e 25 mensais disponíveis, duas solicitações simultâneas de 7 unidades cada não cabem juntas. A primeira reserva deixa 3 diárias e 18 mensais. A segunda não reserva nada. Se o custo confirmado for 3, ficam disponíveis 7 diárias e 22 mensais. O gasto registrado é de 3 unidades.

Se a reserva de 7 ocorrer em 31 de janeiro às 23h59 UTC e a confirmação de 3 chegar em 1º de fevereiro às 00h01 UTC, liberar 4 nas cotas de 31 de janeiro e de janeiro. As cotas de fevereiro permanecem intactas. Repetir a confirmação não reaplica o ajuste. Os números são ilustrativos e não fixam preços ou limites.
