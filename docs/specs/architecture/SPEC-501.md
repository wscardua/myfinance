# SPEC-501 — Servidor conectado, transporte e isolamento

```yaml
{
  "id": "SPEC-501",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-001.md",
    "docs/architecture/ARQ-01-solution.md",
    "docs/adr/ADR-002.md",
    "docs/adr/ADR-003.md",
    "docs/adr/ADR-004.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md",
    "docs/architecture/ARQ-02-backend.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/architecture/ARQ-04-data.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "security"
  ],
  "tarefas": {
    "TASK-0501": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-001",
    "ADR-002",
    "ADR-003",
    "ADR-004"
  ],
  "requisitos": {
    "FR-001": "ADR-001 · Concentrar regras e inteligência no servidor e operar conectado.",
    "FR-002": "ADR-002 · Organizar oito domínios em um monólito Python com processos especializados no mesmo código-base.",
    "FR-003": "ADR-003 · Definir contratos Protobuf com Buf antes dos clientes e usar gRPC e gRPC-Web.",
    "FR-004": "ADR-004 · Isolar por workspace com autorização no servidor, integridade referencial e RLS transacional."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Client-server online-only.",
      "esperado": "Interrompa o servidor durante uma inclusão. O cliente não confirma operação offline nem atualiza o livro localmente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Monólito modular Python.",
      "esperado": "Inspecione as dependências dos oito módulos. Um caso de uso externo só é chamado pela interface pública do domínio."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Comunicação gRPC e Protobuf.",
      "esperado": "Gere os stubs em checkout limpo. Compare o descritor com a referência, sem tags incompatíveis ou tipos monetários flutuantes."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Multitenancy por workspace.",
      "esperado": "Reutilize conexão de A em B sem autorização no recurso. Leituras e gravações privadas de A são recusadas."
    }
  },
  "arquiteturas": [
    "ARQ-01",
    "ARQ-02",
    "ARQ-03",
    "ARQ-04"
  ]
}
```

## Objetivo e limites

Verificar as decisões de servidor conectado, transporte e isolamento. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-004 · A MD-01 definiu chave primária UUID individual para entidades com identidade própria no workspace. Incluir workspace_id nas chaves estrangeiras entre entidades do mesmo espaço e garantir UNIQUE (workspace_id, id) nas tabelas referenciadas pelo par. Preservar a autorização por recurso e a RLS.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0501** — Revisar backend/src/finance e contracts/proto. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-001](../../adr/ADR-001.md) · [ARQ-01-solution](../../architecture/ARQ-01-solution.md) · [ADR-002](../../adr/ADR-002.md) · [ADR-003](../../adr/ADR-003.md) · [ADR-004](../../adr/ADR-004.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md) · [ARQ-02-backend](../../architecture/ARQ-02-backend.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
