# SPEC-644 — Ordenação, entrega e atomicidade

```yaml
{
  "id": "SPEC-644",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-144.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/adr/ADR-145.md",
    "docs/adr/ADR-146.md",
    "docs/adr/ADR-147.md",
    "docs/adr/ADR-148.md",
    "docs/adr/ADR-149.md",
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
    "TASK-0644": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-144",
    "ADR-145",
    "ADR-146",
    "ADR-147",
    "ADR-148",
    "ADR-149"
  ],
  "requisitos": {
    "FR-001": "ADR-144 · O domínio de origem delimita a sequência das mudanças dependentes pelo workspace, domínio, tipo e identificador do recurso. Registra a posição da mudança junto com o evento na mesma transação da operação, conforme o Transactional Outbox. A posição indica a ordem de negócio. O identificador do evento permite reconhecer reentregas mesmo quando o horário de recebimento muda.",
    "FR-002": "ADR-145 · Quando o consumidor precisar de cada transição, confirmar pelo contrato da assinatura que falta um antecedente obrigatório. Um salto numérico isolado não comprova a ausência. Manter pendente apenas a sequência daquele recurso e consumidor, sem reter bloqueios no banco durante a espera.",
    "FR-003": "ADR-146 · Definir por categoria de evento a janela operacional de recuperação após a entrega. Considerar as dependências dos consumidores, o tempo necessário para recuperação, a sensibilidade dos dados e a disponibilidade da versão histórica na origem. Um consumidor que exige cada transição precisa de acesso à mudança específica. Para um consumidor interessado apenas no estado atual, pode bastar uma consulta autorizada à origem.",
    "FR-004": "ADR-147 · A MD-18 consolidou as filas lógicas em automation.jobs e separou as tentativas em automation.job_attempts e as entregas por evento e consumidor em automation.event_deliveries.",
    "FR-005": "ADR-148 · Quando o efeito local e a conclusão da entrega por evento e consumidor puderem compartilhar uma transação curta no PostgreSQL, gravar ambos na mesma transação. Respeitar os contratos públicos dos domínios e as REV-03, REV-04 e REV-08.",
    "FR-006": "ADR-149 · Registrar a identidade da operação antes da chamada externa e vinculá-la às tentativas da entrega. Preservar a intenção original. Encerrar a transação local antes da chamada. Se a resposta se perder, tratar o resultado como incerto até obter evidência suficiente. Aplicar as REV-04 e REV-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Ordenação de eventos por recurso e consumidor.",
      "esperado": "Entregar estorno antes da alteração e reenviar o estorno. Conferir a ordem das transições no histórico, o estado final estornado e a ausência de efeito duplicado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Recuperação direcionada de eventos anteriores obrigatórios.",
      "esperado": "Entregar o antecedente durante a espera e conferir que a consulta complementar é dispensada. Repetir com uma posição omitida pela assinatura e verificar que a recuperação nem começa."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Retenção de eventos por categoria para recuperação.",
      "esperado": "Simular categorias com prazos distintos e conferir que a expiração de uma janela preserva as entregas pendentes, os registros oficiais, os controles de idempotência e a auditoria."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Registro individual de entrega por evento e consumidor.",
      "esperado": "Entregar o mesmo estorno a dois consumidores. Concluir a atualização de um indicador e interromper a avaliação de um alerta. Retomar o alerta em outro worker e conferir que apenas sua contagem de tentativas aumenta."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Confirmação atômica de efeitos locais no PostgreSQL.",
      "esperado": "Interromper a transação após incrementar um contador e antes de concluir a entrega. Verificar a reversão de ambas as alterações e um único incremento após retomada."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Verificação de resultados incertos conforme as garantias do provedor.",
      "esperado": "Simular aceite seguido de perda da resposta. Confirmar o aceite por consulta, sem novo envio nem indicação prematura de entrega ao destinatário."
    }
  },
  "arquiteturas": [
    "ARQ-09.01",
    "ARQ-09.02",
    "ARQ-09.03",
    "ARQ-09.04",
    "ARQ-09.05",
    "ARQ-09.06"
  ]
}
```

## Objetivo e limites

Verificar as decisões de ordenação, entrega e atomicidade. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-144 · Interromper uma sequência e verificar o avanço de outro recurso independente e de outro consumidor apto a processar o evento.
- ADR-144 · Omitir um evento fora da assinatura e conferir que a omissão prevista não impede o progresso.
- ADR-145 · Fazer a entrega normal coincidir com a recuperação. Conferir um único efeito da alteração, seguido do estorno, e o progresso de outro recurso no mesmo workspace.
- ADR-145 · Simular histórico indisponível, tentativas esgotadas e acesso revogado. Conferir a preservação da pendência, a ausência de efeitos indevidos e a visibilidade restrita da revisão.
- ADR-146 · Recuperar por referência uma versão histórica e conferir que ela corresponde ao evento. Repetir com acesso revogado e com a versão indisponível, sem expor dados restritos ou avançar sobre a lacuna.
- ADR-147 · Reenviar o mesmo evento durante a recuperação e conferir que cada consumidor mantém uma única entrega prevista. Verificar que a limpeza do histórico preserva a pendência.
- ADR-148 · Simular perda da resposta após a confirmação no banco. Conferir que a consulta à entrega concluída evita outro incremento.
- ADR-148 · Executar duas tentativas simultâneas para a mesma entrega. Conferir um único incremento e uma entrega concluída. Repetir com acesso revogado antes da aplicação e conferir que o efeito é impedido.
- ADR-149 · Simular resultado inconclusivo com chave válida e depois expirada. Conferir a preservação da identidade no primeiro caso e a suspensão do reenvio no segundo.
- ADR-149 · Simular revogação de acesso e indisponibilidade prolongada. Conferir limites, revisão autorizada e preservação das reservas de IA sem cobrança confirmada. A L12 permanece aberta.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0644** — Revisar backend/src/finance/modules/automation e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-144](../../adr/ADR-144.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ADR-145](../../adr/ADR-145.md) · [ADR-146](../../adr/ADR-146.md) · [ADR-147](../../adr/ADR-147.md) · [ADR-148](../../adr/ADR-148.md) · [ADR-149](../../adr/ADR-149.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
