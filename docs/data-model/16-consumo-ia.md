# MD-16 — Consumo e saldo das cotas de IA

**Opção B aprovada** · v1.3 · 30/12/2026 · [Etapa 7](INDEX.md)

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

### Verificações previstas

Com 10 unidades diárias e 25 mensais disponíveis, duas solicitações simultâneas de 7 unidades cada não cabem juntas. A primeira reserva deixa 3 diárias e 18 mensais. A segunda não reserva nada. Se o custo confirmado for 3, ficam disponíveis 7 diárias e 22 mensais. O gasto registrado é de 3 unidades.

Se a reserva de 7 ocorrer em 31 de janeiro às 23h59 UTC e a confirmação de 3 chegar em 1º de fevereiro às 00h01 UTC, liberar 4 nas cotas de 31 de janeiro e de janeiro. As cotas de fevereiro permanecem intactas. Repetir a confirmação não reaplica o ajuste. Os números são ilustrativos e não fixam preços ou limites.
