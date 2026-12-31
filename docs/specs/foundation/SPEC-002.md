# SPEC-002 — Tipos compartilhados e geração de contratos

```yaml
{
  "id": "SPEC-002",
  "versao": "0.1.0",
  "estado": "revisao",
  "entrega": "V0.1",
  "fontes": [
    "docs/architecture/ARQ-03-grpc.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/data-model/06-precisao.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "ci/README.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts"
  ],
  "tarefas": {
    "TASK-0002": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Preservar escala e moeda.",
    "FR-002": "Validar data civil sem conversão de fuso.",
    "FR-003": "Impedir incompatibilidade.",
    "FR-004": "Recusar valor incompleto."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Serializar 9007199254740993.01 BRL em um cliente e decodificar no outro, nos dois sentidos.",
      "esperado": "Decimal exato e moeda preservados sem passar por ponto flutuante."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Enviar 29/02/2024 e 29/02/2025.",
      "esperado": "A primeira data volta inalterada e a segunda é rejeitada."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Comparar uma cópia que troca o tipo da tag 1 de Money com a base inicial.",
      "esperado": "Buf sinaliza quebra. Sem base anterior, identificar a primeira geração como referência."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Omitir a moeda ou enviar montante não decimal.",
      "esperado": "Validador recusa a mensagem sem inferir BRL."
    }
  }
}
```

## Objetivo e limites

Entregar o primeiro conjunto Protobuf entre Python e cliente, sem RPC financeiro.

## Fluxo e invariantes

Em contracts/proto, Money usa strings 1 amount e 2 currency. CivilDate usa int32 1 year, 2 month e 3 day. Validar presença e calendário no servidor. Separar DATE de Timestamp.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-204](../contracts/SPEC-204.md) · [SPEC-306](../database/SPEC-306.md)

## Impacto e execução

Depende de [SPEC-001](SPEC-001.md).

**TASK-0002** — Configurar Buf, fixar geradores e dependências, gerar stubs Python para grpc.aio e tipos do cliente. Guardar a referência local da primeira geração e executar lint, build, generate e breaking nas seguintes.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.

Fontes · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [06-precisao](../../data-model/06-precisao.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [README](../../../ci/README.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
