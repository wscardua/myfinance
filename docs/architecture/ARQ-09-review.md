# ARQ-09 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 30 decisões** · v1.1 · 27/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [ARQ-09](ARQ-09-events.md) mantém a fila persistente e o Transactional Outbox no PostgreSQL. Cada consumidor acompanha suas entregas e evita repetir efeitos na recuperação. O worker consolidado distribui capacidade entre filas, preservando as reservas para operações prioritárias. A administração acompanha separadamente a espera por uma vaga, os bloqueios e a disponibilidade dos indicadores.

## Decisões por questão

| Questão | Decisão aprovada |
|---|---|
| ARQ-09.01 | [ADR-144 — Ordenação de eventos por recurso e consumidor](../adr/ADR-144.md) |
| ARQ-09.02 | [ADR-145 — Recuperação direcionada de eventos anteriores obrigatórios](../adr/ADR-145.md) |
| ARQ-09.03 | [ADR-146 — Retenção de eventos por categoria para recuperação](../adr/ADR-146.md) |
| ARQ-09.04 | [ADR-147 — Registro individual de entrega por evento e consumidor](../adr/ADR-147.md) |
| ARQ-09.05 | [ADR-148 — Confirmação atômica de efeitos locais no PostgreSQL](../adr/ADR-148.md) |
| ARQ-09.06 | [ADR-149 — Verificação de resultados incertos conforme as garantias do provedor](../adr/ADR-149.md) |
| ARQ-09.07 | [ADR-150 — Circuit breaker por operação da integração e escopo da falha](../adr/ADR-150.md) |
| ARQ-09.08 | [ADR-151 — Estado compartilhado do circuit breaker no PostgreSQL](../adr/ADR-151.md) |
| ARQ-09.09 | [ADR-152 — Reserva renovável para tarefas longas](../adr/ADR-152.md) |
| ARQ-09.10 | [ADR-153 — Pontos de retomada validados para tarefas interrompidas](../adr/ADR-153.md) |
| ARQ-09.11 | [ADR-154 — Cancelamento de tarefas com confirmação da parada local](../adr/ADR-154.md) |
| ARQ-09.12 | [ADR-155 — Reaproveitamento de resultados de leitura após cancelamento](../adr/ADR-155.md) |
| ARQ-09.13 | [ADR-156 — Aumento gradual de prioridade por tempo de espera elegível](../adr/ADR-156.md) |
| ARQ-09.14 | [ADR-157 — Capacidade compartilhada entre filas com limites de concorrência](../adr/ADR-157.md) |
| ARQ-09.15 | [ADR-158 — Estimativa de recursos por tipo e porte da etapa](../adr/ADR-158.md) |
| ARQ-09.16 | [ADR-159 — Lotes adaptativos para etapas divisíveis](../adr/ADR-159.md) |
| ARQ-09.17 | [ADR-160 — Isolamento de falhas por unidade em lotes divisíveis](../adr/ADR-160.md) |
| ARQ-09.18 | [ADR-161 — Pendência de revisão humana vinculada à tarefa](../adr/ADR-161.md) |
| ARQ-09.19 | [ADR-162 — Liberação após revisão humana por evento e reconciliação periódica](../adr/ADR-162.md) |
| ARQ-09.20 | [ADR-163 — Recuperação de agendamentos perdidos por finalidade](../adr/ADR-163.md) |
| ARQ-09.21 | [ADR-164 — Sobreposição de execuções agendadas por rotina e escopo](../adr/ADR-164.md) |
| ARQ-09.22 | [ADR-165 — Registro atômico da ocorrência agendada e do vínculo com a tarefa](../adr/ADR-165.md) |
| ARQ-09.23 | [ADR-166 — Vigência explícita das alterações de horário de rotinas agendadas](../adr/ADR-166.md) |
| ARQ-09.24 | [ADR-167 — Retomada configurável após pausa administrativa de uma rotina](../adr/ADR-167.md) |
| ARQ-09.25 | [ADR-168 — Fila administrativa de revisão para tarefas com tentativas esgotadas](../adr/ADR-168.md) |
| ARQ-09.26 | [ADR-169 — Reprocessamento seletivo após revisão administrativa](../adr/ADR-169.md) |
| ARQ-09.27 | [ADR-170 — Reprocessamento administrativo em lote com escopo explícito](../adr/ADR-170.md) |
| ARQ-09.28 | [ADR-171 — Monitoramento das filas por estado e motivo da espera](../adr/ADR-171.md) |
| ARQ-09.29 | [ADR-172 — Alertas de espera prolongada nas filas](../adr/ADR-172.md) |
| ARQ-09.30 | [ADR-173 — Falhas na coleta dos indicadores de fila](../adr/ADR-173.md) |

## Riscos e verificações futuras

| Questões | Risco | Cenário a verificar |
|---|---|---|
| 01 a 08 | Uma reentrega pode duplicar um efeito ou interromper uma sequência. | Simular evento fora de ordem, falha após gravação local e resposta externa tardia. Conferir cada consumidor e reconciliar resultados incertos antes de reenviar. |
| 09 a 12 | Uma tarefa interrompida pode continuar com reserva ou acesso vencido. | Perder a reserva durante uma etapa longa, cancelar e revogar acesso. Verificar a retomada e o reaproveitamento autorizado. |
| 13 a 19 | Lotes grandes ou revisões humanas podem ocupar vagas necessárias a operações financeiras. | Concorrer importações, OCR e análises de IA com operações interativas. Medir a latência e conferir a liberação de vagas durante a revisão. |
| 20 a 24 | Uma rotina pode perder ou duplicar uma ocorrência. | Interromper uma coleta diária de [cotações](../adr/ADR-087.md), alterar o horário e retomar após pausa. Conferir as ocorrências e a preservação dos valores liquidados. |
| 25 a 27 | Um lote administrativo pode repetir itens concluídos ou incluir recursos sem autorização atual. | Alterar permissões após a seleção e verificar a revalidação e o resultado de cada tarefa. |
| 28 a 30 | O painel pode confundir bloqueio com saturação ou ausência de leitura com recuperação. | Combinar bloqueios, interromper a coleta durante um alerta crítico e retomá-la com a fila ainda em atraso. |

## Limites e próximos passos

Aplicam-se as [REV-01, REV-03, REV-04, REV-06 e REV-08](REVIEW.md). Workers revalidam acesso ao workspace e ao recurso. Os [MCPs administrativos e de usuário](../adr/ADR-086.md) permanecem separados. O motor financeiro realiza os cálculos e mudanças financeiras sugeridas pela IA exigem confirmação do usuário.

As [lacunas L02 e L12](GAPS.md) seguem abertas para validação com a ARQ-12. Os testes acima ainda não foram executados. Limites de recursos, janelas de alerta e tolerâncias dependem de medições.

**Aprovação** — Em 27/12/2026, o proprietário aprovou o encerramento conceitual da ARQ-09 e autorizou a abertura da [ARQ-10](ARQ-10-security.md), sobre segurança e privacidade. A implementação continua condicionada à conclusão da arquitetura e da especificação.
