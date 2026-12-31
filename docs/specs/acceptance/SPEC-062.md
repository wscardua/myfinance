# SPEC-062 — L02 · Governança dos recursos computacionais

```yaml
{
  "id": "SPEC-062",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-151.md",
    "docs/adr/ADR-152.md",
    "docs/adr/ADR-156.md",
    "docs/adr/ADR-157.md",
    "docs/adr/ADR-158.md",
    "docs/adr/ADR-159.md",
    "docs/adr/ADR-171.md",
    "docs/adr/ADR-172.md",
    "docs/adr/ADR-173.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/architecture/ARQ-12-operations.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "performance"
  ],
  "tarefas": {
    "TASK-0062": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L02"
  ],
  "requisitos": {
    "FR-001": "Governança dos recursos computacionais"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar estimativa e medição sob carga mista.",
      "esperado": "Recursos medidos por etapa e filas respeitam as reservas configuradas."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L02. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Comparação do consumo estimado e observado por etapa e do custo de coordenação dos lotes adaptativos sob saturação com capacidade compartilhada entre filas, espera por classe e latência financeira, consistência e custo dos indicadores por motivo, calibração dos limites e janelas de alerta e da tolerância a atrasos na coleta, medição da contenção no estado do disjuntor e do custo das renovações de reservas

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0062** — Conferir o relatório no ponto do backlog indicado para L02. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **performance** — Registrar carga sintética, ambiente, configuração, tempo e custo. Comparar com metas documentadas e distinguir medições de metas ainda não aprovadas.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-151](../../adr/ADR-151.md) · [ADR-152](../../adr/ADR-152.md) · [ADR-156](../../adr/ADR-156.md) · [ADR-157](../../adr/ADR-157.md) · [ADR-158](../../adr/ADR-158.md) · [ADR-159](../../adr/ADR-159.md) · [ADR-171](../../adr/ADR-171.md) · [ADR-172](../../adr/ADR-172.md) · [ADR-173](../../adr/ADR-173.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
