# SPEC-656 — Capacidade e revisão de trabalhos

```yaml
{
  "id": "SPEC-656",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-156.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/adr/ADR-157.md",
    "docs/adr/ADR-158.md",
    "docs/adr/ADR-159.md",
    "docs/adr/ADR-160.md",
    "docs/adr/ADR-161.md",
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
    "TASK-0656": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-156",
    "ADR-157",
    "ADR-158",
    "ADR-159",
    "ADR-160",
    "ADR-161"
  ],
  "requisitos": {
    "FR-001": "ADR-156 · Na fila persistente, elevar gradualmente a prioridade efetiva das tarefas que aguardam uma vaga compartilhada, até o teto da respectiva classe. Em caso de empate na prioridade efetiva, atender primeiro a tarefa com maior tempo acumulado de espera elegível.",
    "FR-002": "ADR-157 · Compartilhar entre as filas lógicas do worker consolidado apenas a capacidade não reservada. Preservar as vagas destinadas às tarefas prioritárias e a prioridade das operações financeiras sobre o processamento em segundo plano conforme as REV-01 e REV-06.",
    "FR-003": "ADR-158 · Antes de admitir uma etapa na capacidade compartilhada, estimar CPU, pico de memória e conexões com o PostgreSQL usando regras determinísticas configuráveis por tipo e porte da etapa. Usar dados disponíveis antes do processamento e uma estimativa conservadora quando faltarem informações. A solução inicial dispensa um modelo de IA dedicado à estimativa.",
    "FR-004": "ADR-159 · Ajustar o tamanho de cada lote à estimativa de recursos e à capacidade compartilhada disponível. Aplicar somente a etapas com unidades independentes e limites de divisão conhecidos. Preservar operações indivisíveis, inclusive as que exigem atomicidade financeira.",
    "FR-005": "ADR-160 · Em lotes divisíveis, quando a falha for comprovadamente local, preservar os resultados válidos, registrar a pendência da unidade afetada e permitir que o trabalho independente avance. Manter bloqueadas as etapas e conclusões que dependam dessa unidade. Se a falha for compartilhada ou seu alcance for incerto, suspender o escopo afetado para avaliação. Preservar a atomicidade das operações indivisíveis.",
    "FR-006": "ADR-161 · O domínio responsável registra a pendência de revisão e a vincula à tarefa e à versão da fonte. Enquanto houver trabalho independente, permitir seu avanço. Quando restarem apenas etapas bloqueadas por revisão, manter a tarefa pendente, fora da seleção pelos workers, e liberar a reserva de execução."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Aumento gradual de prioridade por tempo de espera elegível.",
      "esperado": "Manter uma reindexação elegível sob fluxo contínuo de tarefas recentes. Conferir o teto da classe e o desempate pelo tempo elegível acumulado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Capacidade compartilhada entre filas com limites de concorrência.",
      "esperado": "Manter a fila de importações vazia e acumular tarefas de OCR. Verificar que o processamento cresce apenas até o primeiro limite aplicável e preserva as vagas reservadas."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Estimativa de recursos por tipo e porte da etapa.",
      "esperado": "Comparar lotes de OCR com a mesma quantidade de páginas e resoluções diferentes. Variar também o paralelismo mantendo o documento original."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Lotes adaptativos para etapas divisíveis.",
      "esperado": "Em um exemplo de dez páginas independentes, concluir as três primeiras, interromper o worker e retomar com lotes de cinco e duas páginas. Conferir as dez identidades e a ausência de omissões ou efeitos duplicados."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Isolamento de falhas por unidade em lotes divisíveis.",
      "esperado": "Simular falha na página 7 de um documento de 300 páginas. Com as demais páginas independentes e válidas, exibir 299 de 300 processadas e identificar a pendência. Manter bloqueada a reconstrução de uma tabela que dependa da página 7."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Pendência de revisão humana vinculada à tarefa.",
      "esperado": "Adiar uma revisão e reconectar o cliente. Verificar o progresso, a ausência de reserva ativa e a preservação das tentativas, do prazo e do tempo elegível anterior."
    }
  },
  "arquiteturas": [
    "ARQ-09.13",
    "ARQ-09.14",
    "ARQ-09.15",
    "ARQ-09.16",
    "ARQ-09.17",
    "ARQ-09.18"
  ]
}
```

## Objetivo e limites

Verificar as decisões de capacidade e revisão de trabalhos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-156 · Comparar tarefas com o mesmo horário de criação e períodos diferentes de bloqueio. Conferir que pausas e intervalos obrigatórios não aumentam a prioridade.
- ADR-156 · Medir espera por classe, consumo de recursos e latência financeira sob saturação. Verificar as reservas e os limites por fila e workspace. Os tetos e intervalos dependem da especificação e dos testes da L02.
- ADR-157 · Simular uma vaga livre com memória insuficiente para OCR. Conferir que uma tarefa elegível mais leve pode avançar sem exceder os limites.
- ADR-157 · Disputar a última vaga entre dois workers e verificar uma única admissão. Retomar as importações durante a carga documental e medir espera, utilização de recursos e latência financeira conforme a L02.
- ADR-158 · Simular entradas com metadados incompletos e conferir o uso da estimativa conservadora sem ultrapassar as reservas prioritárias.
- ADR-158 · Sob carga mista, medir consumo estimado e observado por recurso, espera de tarefas grandes e latência das operações financeiras.
- ADR-159 · Simular capacidade inferior ao mínimo admissível e conferir que a tarefa aguarda sem ocupar vaga. Introduzir uma tarefa prioritária entre lotes e verificar a nova seleção.
- ADR-159 · Reduzir a capacidade durante uma operação indivisível e conferir que ela não é fracionada.
- ADR-160 · Recuperar a página 7, revalidar a tabela e conferir que o progresso conta cada página uma única vez. Verificar que a IA omite conclusões dependentes enquanto faltar evidência.
- ADR-160 · Simular indisponibilidade de um serviço compartilhado e verificar a suspensão do escopo afetado conforme o ADR-150, sem disparar novas tentativas individuais em massa.
- ADR-161 · Resolver uma de duas pendências. Verificar que somente as etapas independentes da pendência restante avançam. Repetir a confirmação e verificar que o trabalho não é duplicado.
- ADR-161 · Simular acesso revogado, versão da fonte alterada, cancelamento e expiração. Conferir que a decisão não libera trabalho indevido nem revela dados restritos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0656** — Revisar backend/src/finance/modules/automation e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-156](../../adr/ADR-156.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ADR-157](../../adr/ADR-157.md) · [ADR-158](../../adr/ADR-158.md) · [ADR-159](../../adr/ADR-159.md) · [ADR-160](../../adr/ADR-160.md) · [ADR-161](../../adr/ADR-161.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
