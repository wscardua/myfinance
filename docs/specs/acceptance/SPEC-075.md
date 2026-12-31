# SPEC-075 — L15 · Orçamento operacional de infraestrutura e IA

```yaml
{
  "id": "SPEC-075",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-388.md",
    "docs/architecture/ARQ-12-operations.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "performance"
  ],
  "tarefas": {
    "TASK-0075": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L15"
  ],
  "requisitos": {
    "FR-001": "Orçamento operacional de infraestrutura e IA"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Atingir a cota configurada em ensaio local.",
      "esperado": "Sem expansão automática ou interrupção das rotinas financeiras essenciais."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L15. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Conferir projeções por serviço, cotas de IA e alertas progressivos em diferentes volumes. Validar orçamento, proteção de serviços essenciais e aprovação antes de ampliar capacidade.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0075** — Conferir o relatório no ponto do backlog indicado para L15. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **performance** — Registrar carga sintética, ambiente, configuração, tempo e custo. Comparar com metas documentadas e distinguir medições de metas ainda não aprovadas.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-388](../../adr/ADR-388.md) · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
