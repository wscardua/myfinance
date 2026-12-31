# SPEC-650 — Falhas, reservas e cancelamento

```yaml
{
  "id": "SPEC-650",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-150.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/adr/ADR-151.md",
    "docs/adr/ADR-152.md",
    "docs/adr/ADR-153.md",
    "docs/adr/ADR-154.md",
    "docs/adr/ADR-155.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "async",
    "operations",
    "security"
  ],
  "tarefas": {
    "TASK-0650": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-150",
    "ADR-151",
    "ADR-152",
    "ADR-153",
    "ADR-154",
    "ADR-155"
  ],
  "requisitos": {
    "FR-001": "ADR-150 · Combinar os limites de cada tarefa com um disjuntor (circuit breaker) que coordena as chamadas à operação externa afetada. Distinguir indisponibilidade compartilhada, restrição de cota, problema de credencial e erro de entrada. Uma falha isolada de um workspace não deve interromper os demais. Manter em funcionamento as operações independentes.",
    "FR-002": "ADR-151 · Persistir no PostgreSQL o estado do circuit breaker por integração, operação e escopo da falha. Registrar o prazo da pausa, a rodada de recuperação vigente e as reservas temporárias de chamadas de teste. Usar identificadores de escopo sem armazenar credenciais ou conteúdo privado.",
    "FR-003": "ADR-152 · Cada reserva temporária de execução (lease) na fila PostgreSQL tem identidade própria. Uma nova reserva da mesma tarefa recebe outra identidade, mesmo quando o mesmo worker reassume a execução. O worker solicita a renovação por um sinal periódico de atividade (heartbeat).",
    "FR-004": "ADR-153 · Em etapas longas e divisíveis, registrar pontos de retomada (checkpoints) por unidade ou lote concluído. Associar cada ponto à execução, à etapa, às versões efetivas das entradas e do perfil, às dependências e às referências dos resultados persistidos. Um contador de progresso isolado não comprova que o trabalho pode ser reaproveitado.",
    "FR-005": "ADR-154 · Ao receber CancelJob, validar no servidor o acesso ao workspace, à tarefa e aos recursos envolvidos. Registrar o pedido autorizado de forma idempotente. Repetir o pedido ou reconectar o cliente deve permitir consultar a situação da mesma tarefa, conforme as REV-04 e REV-08.",
    "FR-006": "ADR-155 · Após a confirmação do cancelamento, exigir um novo pedido explícito do usuário para refazer uma tarefa de leitura. Manter a execução anterior cancelada. Aplicar os critérios de admissão e atribuir à nova execução identidade, prazo, orçamento e instante de referência próprios. Distinguir uma nova intenção da retransmissão do mesmo pedido conforme a REV-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Circuit breaker por operação da integração e escopo da falha.",
      "esperado": "Simular indisponibilidade da consulta de cotações de criptomoedas e verificar que outra integração independente continua disponível. Repetir com uma credencial inválida restrita a um workspace."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Estado compartilhado do circuit breaker no PostgreSQL.",
      "esperado": "Reiniciar o worker durante uma pausa e conferir que a operação permanece suspensa até o prazo previsto, sem bloquear outro escopo independente."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Reserva renovável para tarefas longas.",
      "esperado": "Simular OCR com avanço regular além da validade inicial e conferir as renovações sem extensão do prazo máximo. Repetir com sinais periódicos sem avanço até atingir o limite."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Pontos de retomada validados para tarefas interrompidas.",
      "esperado": "Interromper o OCR de 300 páginas após persistir 210 resultados independentes. Com todos válidos, processar as 90 páginas restantes. Se apenas um dos 210 resultados estiver ilegível e não houver dependentes, processar 91 páginas."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Cancelamento de tarefas com confirmação da parada local.",
      "esperado": "Cancelar antes do início e durante o OCR. Repetir o pedido após reconexão e verificar que o progresso reflete a mesma tarefa."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Reaproveitamento de resultados de leitura após cancelamento.",
      "esperado": "Cancelar após persistir 210 de 300 páginas independentes. Solicitar nova análise e, com as 210 unidades válidas, conferir que apenas 90 páginas exigem OCR. Verificar as duas identidades e o estado cancelado da primeira execução."
    }
  },
  "arquiteturas": [
    "ARQ-09.07",
    "ARQ-09.08",
    "ARQ-09.09",
    "ARQ-09.10",
    "ARQ-09.11",
    "ARQ-09.12"
  ]
}
```

## Objetivo e limites

Verificar as decisões de falhas, reservas e cancelamento. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-150 · Simular recuperação parcial e nova falha no estado semiaberto. Conferir o limite de testes, a renovação da pausa e a retomada gradual após estabilização.
- ADR-150 · Durante a pausa, expirar uma tarefa, revogar uma permissão e manter uma entrega de resultado incerto. Conferir que nenhuma dessas operações é disparada automaticamente como teste.
- ADR-151 · Simular disputa pela última vaga de teste. Interromper o worker que a reservou e verificar a recuperação da capacidade após o vencimento.
- ADR-151 · Iniciar outra rodada e entregar uma resposta tardia da anterior. Conferir que o novo estado e as reservas vigentes permanecem intactos.
- ADR-151 · Medir latência, volume de operações e espera por bloqueios sob concorrência. As lacunas L02 e L12 permanecem abertas.
- ADR-152 · Interromper um worker, deixar sua reserva expirar e atribuir a tarefa a outro. Rejeitar a renovação e a publicação tardias da primeira reserva, inclusive se o identificador do worker for reutilizado.
- ADR-152 · Simular cancelamento e revogação de acesso antes da renovação. Conferir que a reserva não é prorrogada e que resultados não autorizados não são publicados.
- ADR-153 · Alterar uma dependência compartilhada e verificar a invalidação das unidades afetadas. Simular impacto indeterminado e conferir o reinício da etapa.
- ADR-153 · Trocar o worker e simular gravação tardia pela reserva vencida. Revogar o acesso antes da retomada e conferir que os derivados restritos permanecem inacessíveis.
- ADR-154 · Simular interrupção do worker após registrar o pedido. Verificar o encerramento após perda da reserva, sem retomada ou publicação pelo worker anterior.
- ADR-154 · Inverter a ordem de confirmação da conclusão e do pedido de cancelamento. Conferir um único estado final em cada caso.
- ADR-154 · Receber consumo de IA após o cancelamento. Conciliar a tentativa uma vez e impedir a publicação da resposta tardia.
- ADR-155 · Alterar apenas o modelo de embeddings e conferir se o OCR compatível permanece reutilizável. Excluir uma unidade e revogar o acesso a outra fonte. Refazer apenas o trabalho necessário e autorizado.
- ADR-155 · Receber uma resposta tardia com dados de consumo. Conciliar o custo na execução original e verificar que o conteúdo não integra a nova análise.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0650** — Revisar backend/src/finance/modules/automation e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-150](../../adr/ADR-150.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ADR-151](../../adr/ADR-151.md) · [ADR-152](../../adr/ADR-152.md) · [ADR-153](../../adr/ADR-153.md) · [ADR-154](../../adr/ADR-154.md) · [ADR-155](../../adr/ADR-155.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
