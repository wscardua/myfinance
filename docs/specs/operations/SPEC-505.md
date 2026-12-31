# SPEC-505 — Armazenamento, eventos e infraestrutura

```yaml
{
  "id": "SPEC-505",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-005.md",
    "docs/architecture/ARQ-01-solution.md",
    "docs/adr/ADR-006.md",
    "docs/adr/ADR-007.md",
    "docs/adr/ADR-008.md",
    "docs/adr/ADR-009.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md",
    "docs/architecture/ARQ-04-data.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "performance"
  ],
  "tarefas": {
    "TASK-0505": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-005",
    "ADR-006",
    "ADR-007",
    "ADR-008",
    "ADR-009"
  ],
  "requisitos": {
    "FR-001": "ADR-005 · Começar em AWS com RDS, S3 privado, IAM, VPC e capacidade de aplicação a dimensionar.",
    "FR-002": "ADR-006 · Usar uma instância PostgreSQL por ambiente, RDS em produção, com schemas por domínio e pgvector.",
    "FR-003": "ADR-007 · Guardar objetos e versões no S3 privado e metadados no PostgreSQL. Emular S3 no desenvolvimento.",
    "FR-004": "ADR-008 · A MD-18 consolidou as filas lógicas em automation.jobs e separou as tentativas em automation.job_attempts e as entregas por evento e consumidor em automation.event_deliveries.",
    "FR-005": "ADR-009 · Persistir eventos críticos na mesma transação da operação via Transactional Outbox."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar AWS com infraestrutura enxuta.",
      "esperado": "Confira o plano de infraestrutura local contra ADR-386. Nenhum recurso extra é provisionado ou exposto publicamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar RDS PostgreSQL e pgvector.",
      "esperado": "Migrar uma base limpa. Schemas de domínio distintos e extensão vetorial compartilham o banco previsto para o ambiente."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar S3 em produção e emulação local.",
      "esperado": "Tentar ler objeto privado pela chave sem autorização. Nenhum byte é exposto e a versão correta permanece referenciada no banco."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Fila persistente PostgreSQL.",
      "esperado": "Persistir tarefas no PostgreSQL com reserva curta, lease e tentativas controladas."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Arquitetura orientada a eventos.",
      "esperado": "Abortar o commit do produtor. Não deve existir evento visível para o fato descartado."
    }
  },
  "arquiteturas": [
    "ARQ-01",
    "ARQ-04"
  ]
}
```

## Objetivo e limites

Verificar as decisões de armazenamento, eventos e infraestrutura. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0505** — Revisar infrastructure e ci. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **performance** — Registrar carga sintética, ambiente, configuração, tempo e custo. Comparar com metas documentadas e distinguir medições de metas ainda não aprovadas.

Fontes · [ADR-005](../../adr/ADR-005.md) · [ARQ-01-solution](../../architecture/ARQ-01-solution.md) · [ADR-006](../../adr/ADR-006.md) · [ADR-007](../../adr/ADR-007.md) · [ADR-008](../../adr/ADR-008.md) · [ADR-009](../../adr/ADR-009.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
