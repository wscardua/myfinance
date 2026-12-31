# SPEC-668 — Reprocessamento e monitoramento

```yaml
{
  "id": "SPEC-668",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-168.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/adr/ADR-169.md",
    "docs/adr/ADR-170.md",
    "docs/adr/ADR-171.md",
    "docs/adr/ADR-172.md",
    "docs/adr/ADR-173.md",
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
    "TASK-0668": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-168",
    "ADR-169",
    "ADR-170",
    "ADR-171",
    "ADR-172",
    "ADR-173"
  ],
  "requisitos": {
    "FR-001": "ADR-168 · Quando uma tarefa esgotar as tentativas automáticas, preservar o estado FAILED e o histórico da execução na fila PostgreSQL. Acompanhar a falha em uma fila lógica de revisão vinculada à execução original, usando o PostgreSQL existente. A repetição do registro da mesma falha não deve criar outra pendência.",
    "FR-002": "ADR-169 · Para tarefas divisíveis com tentativas esgotadas, apresentar ao administrador autorizado uma prévia das unidades reaproveitáveis, pendentes ou incompatíveis e das etapas dependentes. Após autorização específica, criar uma nova execução vinculada à revisão operacional e à execução original. Preservar o estado FAILED, o histórico, as datas de referência e os efeitos já confirmados.",
    "FR-003": "ADR-170 · Permitir ao administrador autorizado revisar em conjunto falhas da mesma rotina, com causa comum confirmada e mesmo escopo de permissão. Apresentar uma prévia das tarefas e unidades elegíveis. Vincular a autorização à seleção explícita da prévia. Falhas posteriores exigem outra revisão, mesmo quando correspondem aos mesmos filtros.",
    "FR-004": "ADR-171 · O painel administrativo preserva as contagens por estado persistido. Para cada fila, o indicador de pendências reúne as tarefas em PENDING e RETRY_WAIT. Na mesma leitura e no mesmo escopo autorizado, a soma das elegíveis e das bloqueadas por motivo principal deve coincidir com esse total.",
    "FR-005": "ADR-172 · No painel administrativo, avaliar a espera elegível máxima separadamente por fila e classe de prioridade. Considerar apenas tarefas aptas a disputar uma vaga, conforme o ADR-156.",
    "FR-006": "ADR-173 · No painel administrativo, mostrar a última leitura válida e seu horário. Quando o tempo sem atualização ultrapassar a tolerância configurada, marcar os indicadores afetados como desatualizados e emitir um alerta específico de falha na coleta."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Fila administrativa de revisão para tarefas com tentativas esgotadas.",
      "esperado": "Registrar simultaneamente a mesma falha por dois workers e conferir que existe uma única pendência. Verificar que uma falha de outra execução da mesma rotina continua identificável separadamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Reprocessamento seletivo após revisão administrativa.",
      "esperado": "Simular dez ativos com nove preços válidos e uma consulta recusada. Conferir que a prévia identifica apenas o ativo pendente para nova coleta e que as duas execuções permanecem distinguíveis."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Reprocessamento administrativo em lote com escopo explícito.",
      "esperado": "Em um exemplo sintético com 150 tarefas, excluir 30 já resolvidas e outras 5 com resultado incerto sem garantia de reenvio. Conferir as 115 elegíveis e autorizar apenas parte delas."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Monitoramento das filas por estado e motivo da espera.",
      "esperado": "Em um cenário hipotético de 100 pendências, conferir que 80 em revisão e 15 bloqueadas apenas por dependências deixam cinco elegíveis. Calcular a espera máxima somente entre essas cinco."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Alertas de espera prolongada nas filas.",
      "esperado": "Simular um pico breve abaixo do patamar crítico e uma demora persistente. Somente a segunda deve abrir aviso."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Falhas na coleta dos indicadores de fila.",
      "esperado": "Interromper a coleta durante um alerta crítico. Conferir a sinalização após a tolerância e a preservação do incidente de espera."
    }
  },
  "arquiteturas": [
    "ARQ-09.25",
    "ARQ-09.26",
    "ARQ-09.27",
    "ARQ-09.28",
    "ARQ-09.29",
    "ARQ-09.30"
  ]
}
```

## Objetivo e limites

Verificar as decisões de reprocessamento e monitoramento. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-168 · Encerrar a revisão com justificativa e conferir a preservação do estado FAILED, das tentativas e do consumo, sem reenvio automático.
- ADR-168 · Simular acesso administrativo sem permissão para a rotina e verificar o bloqueio. Conferir que a visão autorizada não expõe conteúdo privado nem credenciais.
- ADR-169 · Invalidar outra unidade após a prévia. Conferir que a autorização anterior não permite ampliar o escopo automaticamente.
- ADR-169 · Simular autorização revogada e resposta externa inconclusiva. Verificar que a revisão por si só não libera consultas indevidas nem repete efeitos confirmados.
- ADR-170 · Após a prévia, resolver uma tarefa selecionada, revogar a permissão de outra e registrar nova falha com a mesma causa. Conferir que nenhuma das três inicia reprocessamento nesse lote.
- ADR-170 · Reenviar a autorização e simular a abertura do circuito durante a recuperação. Verificar a ausência de duplicidades, a pausa das chamadas afetadas e o histórico por tarefa.
- ADR-171 · Para uma tarefa com dois bloqueios, liberar o principal e verificar que o segundo assume seu lugar sem duplicar a contagem. Ao liberar o último, conferir a transição para elegível.
- ADR-171 · Avaliar consistência e custo de atualização sob carga na L02, que permanece aberta.
- ADR-172 · Atingir o patamar crítico durante a janela e, em outro cenário, após a abertura do aviso. Conferir a comunicação imediata em ambos.
- ADR-172 · Repetir leituras críticas e depois normalizar a fila. Conferir o agrupamento e a comunicação de recuperação sem misturar classes.
- ADR-172 · Medir o tempo até o aviso e a latência das operações financeiras sob carga.
- ADR-173 · Retomar a coleta com espera ainda crítica. Verificar que apenas a falha de coleta foi resolvida.
- ADR-173 · Receber em seguida uma leitura válida sem tarefas elegíveis. Conferir a comunicação de normalização da espera.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0668** — Revisar backend/src/finance/modules/automation e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-168](../../adr/ADR-168.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ADR-169](../../adr/ADR-169.md) · [ADR-170](../../adr/ADR-170.md) · [ADR-171](../../adr/ADR-171.md) · [ADR-172](../../adr/ADR-172.md) · [ADR-173](../../adr/ADR-173.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
