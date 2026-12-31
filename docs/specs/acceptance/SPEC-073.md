# SPEC-073 — L13 · Testes de carga

```yaml
{
  "id": "SPEC-073",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-386.md",
    "docs/architecture/ARQ-12-operations.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "performance"
  ],
  "tarefas": {
    "TASK-0073": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L13"
  ],
  "requisitos": {
    "FR-001": "Testes de carga"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Executar importação e embeddings junto com consultas.",
      "esperado": "Relatório por carga inclui latência, espera, CPU e memória para comparar com metas vigentes."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L13. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Medir latência das consultas, espera nas filas, CPU e memória durante importações, processamento de documentos e embeddings na EC2 inicial. Comparar com e sem carga de fundo e registrar se os limites preservam o serviço interativo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0073** — Conferir o relatório no ponto do backlog indicado para L13. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **performance** — Registrar carga sintética, ambiente, configuração, tempo e custo. Comparar com metas documentadas e distinguir medições de metas ainda não aprovadas.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-386](../../adr/ADR-386.md) · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
