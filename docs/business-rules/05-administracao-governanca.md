# Bloco 5 — Administração e governança

**Administração e governança · RN-05.01 aprovada** · v1.3 · 31/12/2026 · [Etapa 6](INDEX.md)

## Regras vigentes

- Manter [interfaces MCP separadas](../adr/ADR-086.md) para administração e usuários. Verificar no servidor o acesso ao workspace, à ferramenta e a cada recurso, inclusive em execuções automáticas. O [MFA](../adr/ADR-192.md) permanece como melhoria futura.
- Reservar o [painel de feedback](../adr/ADR-234.md) ao administrador geral. O usuário controla a própria avaliação e envia sugestões e pedidos de suporte pela [Central de Ajuda e Sugestões](../adr/ADR-235.md). Na V1.0, o [administrador geral atende diretamente](../adr/ADR-345.md), sem revisor ou delegação.
- Aplicar os [limites por tarefa](../adr/ADR-063.md) e a [reserva por tentativa](../adr/ADR-061.md). Preservar o orçamento separado de avaliações e as funções determinísticas, operações financeiras essenciais e backups conforme o [ADR-388](../adr/ADR-388.md). Ampliar capacidade contratada exige aprovação explícita.

## RN-05.01 — Renovação das cotas de IA

Ambas as opções mantêm os limites de cada execução.

| Opção | Regra | Consequência |
|---|---|---|
| A · Mensal | Renovar as cotas a cada mês. | Acomoda picos legítimos, mas uma automação pode consumir a margem mensal em um dia. |
| B · Diária e mensal | Exigir margem nos dois períodos antes de cada chamada. | Contém picos de consumo, mas pode adiar tarefas opcionais mesmo com saldo mensal disponível. |

### Decisão aprovada · 30/12/2026

**Opção B.** Exigir simultaneamente margem diária e mensal nos limites configuráveis por usuário, finalidade e workspace. Aplicar dias e meses civis em UTC. Verificar e reservar em todos os limites aplicáveis na mesma transação. Uma tentativa conta uma vez em cada período, sem somar os dois controles como gastos distintos. Uma nova tentativa cobrável exige nova verificação.

A cota diária se renova à meia-noite UTC e a mensal no primeiro dia do mês, sem acumular sobras. Manter pendências no período de origem até a [conciliação](../adr/ADR-062.md). Se faltar margem, impedir a chamada, informar o motivo e a próxima renovação aplicável e manter as alternativas manuais. A renovação não dispara reenvio automático.

A [UX-30](../ux/30-cotas-ia.md) limita as chamadas automáticas opcionais dentro de cada cota compartilhada de IA. Sem teto automático definido, suspendê-las nessa cota. Pedidos diretos podem usar o saldo geral disponível, respeitando todos os demais limites. O teto adicional não amplia o orçamento.

A [MD-16](../data-model/16-consumo-ia.md) mantém o consumo apurado e as reservas pendentes por cota e período UTC na mesma transação dos registros da tentativa. O histórico permite reconstruir os totais. Contar cada tentativa uma única vez nos relatórios de gasto, mesmo quando ela afeta várias cotas.

**Exemplo de verificação.** Se a margem diária acabar na terça e ainda houver margem mensal, uma nova tentativa pode ser admitida na quarta após a renovação, desde que passe nas outras verificações. Se o limite mensal também estiver esgotado, a renovação diária não basta.

Se uma tentativa reservada no último dia do mês receber confirmação no mês seguinte, substituir a reserva pelo consumo apurado nos períodos originais. Reprocessar a confirmação não duplica o custo.

Os valores e as faixas de alerta continuam pendentes de medição e orçamento conforme [L15](../architecture/GAPS.md). Esta decisão não autoriza contratação, publicação ou gasto.
