# MD-18 — Filas e histórico de execução

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-09](../architecture/ARQ-09-events.md) prevê filas lógicas distintas para documentos, importações, IA, automações, eventos e notificações. O worker consolidado usa a [fila persistente do PostgreSQL](../adr/ADR-008.md) com [limites de concorrência](../adr/ADR-157.md) e capacidade reservada para tarefas prioritárias. A decisão a seguir trata da organização física das tarefas.

| Opção | Organização | Consequência |
|---|---|---|
| A · Tabela por fila | Cada fila lógica tem sua própria tabela de tarefas. | Permite ajustar índices e manutenção por fila. Exige replicar a estrutura e combinar consultas para acompanhar todas as execuções. |
| B · Tabela compartilhada | Uma tabela identifica a fila de cada tarefa. Tentativas, entregas e eventos têm históricos próprios. | Centraliza a reserva e o acompanhamento. Uma fila volumosa pode aumentar a disputa por acesso à tabela. |

## Decisão aprovada · 30/12/2026

**Opção B.** Usar `automation.jobs` como tabela compartilhada, com fila lógica obrigatória para cada tarefa. Preservar a prioridade e os limites por fila, tipo de tarefa e workspace. Usar índices seletivos para separar o trabalho elegível do histórico concluído. Medir espera, concorrência e vazão com carga mista antes de decidir sobre particionamento ou separação física conforme [L13](../architecture/GAPS.md).

### Recorte físico aprovado

Automation mantém os registros de execução. Aplicar [chaves por workspace](01-chaves.md) a tarefas privadas e escopo operacional explícito às rotinas administrativas. Revalidar permissões por recurso no servidor, inclusive antes de publicar resultados. Manter conteúdo privado e credenciais fora do histórico operacional.

| Tabela | Dados e integridade |
|---|---|
| automation.jobs | id UUID, fila, tipo, estado, prioridade, instante de elegibilidade, limite de tentativas, identidade da intenção e dados da reserva vigente. Indexar tarefas pendentes ou aguardando nova tentativa por fila, elegibilidade e prioridade. Registrar pedido de cancelamento, último sinal de atividade e último progresso em instantes distintos quando ocorrerem. Indexar vencimento de reservas em execução. |
| automation.job_attempts | Identificar tarefa, número da tentativa, worker, reserva, início, término, progresso e resultado. Exigir unicidade do número por tarefa. Preservar o histórico ao retomar. |
| automation.scheduled_tasks | Registrar regra, fuso e próxima execução. Vincular cada ocorrência à tarefa com [confirmação atômica](../adr/ADR-165.md). |
| automation.outbox_events | Registrar o evento na [mesma transação](../adr/ADR-009.md) do fato de origem. Preservar identidade, versão, recurso e ordem aplicável. |
| automation.event_deliveries | Exigir unicidade por evento e consumidor no escopo autorizado. Repetições usam a [mesma identidade](../adr/ADR-147.md). Preservar entregas concluídas de outros consumidores. |

- Reservar em transação curta conforme a [ARQ-04](../architecture/ARQ-04-data.md), respeitando a [espera elegível](../adr/ADR-156.md). Processar OCR, inferência e chamadas externas sem manter o bloqueio da reserva.
- Cada nova reserva tem identidade própria. Impedir que um worker com [reserva expirada](../adr/ADR-152.md) publique resultados. Confirmar [efeitos locais e entrega](../adr/ADR-148.md) atomicamente quando possível. Verificar [resultados externos incertos](../adr/ADR-149.md) antes de repetir chamadas.
- Renovar somente a reserva válida do worker autorizado, sem reiniciar o limite de tempo sem progresso. Um [pedido de cancelamento](../adr/ADR-154.md) aceito bloqueia renovação, retomada e conclusão tardia. Confirmar CANCELLED após garantir a parada local. Preservar efeitos já confirmados.
- Ao esgotar as tentativas, manter a tarefa em FAILED e preservar a [revisão operacional](../adr/ADR-168.md) separada do atendimento de suporte. A criação de outra tentativa não reinicia limites de consumo de IA nem cria uma nova intenção financeira.

A [PB-19](../contracts/19-reconexao.md) recupera o estado atual das tarefas e os avisos relevantes individualmente. Reconectar não repete comandos nem marca mensagens como lidas. O resumo do cliente preserva o histórico de tentativas e as obrigações de entrega no servidor.

A [PB-37](../contracts/37-alertas.md) mantém a leitura em automation.financial_alert_reads. Usar chave primária (workspace_id, user_id, alert_id), todos UUID. Atualizar read_revision BIGINT positiva e read_at TIMESTAMPTZ apenas ao avançar a revisão. Não copiar conteúdo financeiro.

### Reservas para coleta pública · [UX-26](../ux/26-consultas-cotacoes.md)

- Em automation.quote_quota_periods, chave por cota UUID e início TIMESTAMPTZ. Manter fim exclusivo TIMESTAMPTZ posterior ao início, unidade TEXT, consumo e reservas totais e extras em NUMERIC não negativos, obrigatórios. Os extras já integram os totais. Impedir períodos sobrepostos por cota.
- Em automation.quote_quota_reservations, chave por operação externa UUID, tentativa faturável e cota. Registrar período por chave estrangeira, versão da política, finalidade, unidades positivas NUMERIC, estado, criação e atualização TIMESTAMPTZ obrigatórios. Permitir referência de conciliação opcional sem credencial ou conteúdo privado. Indexar pendências por estado e atualização. Vincular a mesma tentativa a todas as cotas aplicáveis.
- Bloquear os períodos em ordem estável na mesma transação. Reservar em todos ou em nenhum. Reservas da coleta programada substituem a parcela protegida correspondente, sem descontá-la duas vezes. Confirmar consumo ou liberar reserva uma vez por evidência no período de origem, inclusive após renovação. Manter pendências incertas para [reconciliação](../adr/ADR-149.md). Definir retenção do histórico conforme a finalidade de conciliação e auditoria.

### Verificação prevista

Uma correção de despesa gera um evento com dois consumidores. O consumidor de notificações conclui a entrega e o de [indicadores](17-indicadores.md) é interrompido. Retomar somente a entrega pendente com outra reserva. Bloquear a gravação tardia pelo worker anterior e conferir que o resumo é atualizado sem duplicar a notificação.

Com OCR em carga máxima, verificar a capacidade reservada para tarefas prioritárias. Solicitar cancelamento durante o OCR e confirmar que o próximo sinal de atividade não renova a reserva nem permite publicar o resultado.
