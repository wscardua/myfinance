# SPEC-032 — ARQ-12 · Infraestrutura e operações

```yaml
{
  "id": "SPEC-032",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-12-operations.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-12-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "performance"
  ],
  "tarefas": {
    "TASK-0032": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-12"
  ],
  "requisitos": {
    "FR-001": "Separar processos e recuperar banco e arquivos em conjunto."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Simular indisponibilidade e restaurar em isolamento.",
      "esperado": "Medir perda de dados financeiros confirmados de até 15 minutos e retomada essencial em até 4 horas, sem reativar exclusões."
    }
  }
}
```

## Objetivo e limites

Separar processos e recuperar banco e arquivos em conjunto. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-886 · Recuperação, publicação e orçamento

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0032** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **performance** — Registrar carga sintética, ambiente, configuração, tempo e custo. Comparar com metas documentadas e distinguir medições de metas ainda não aprovadas.

Fontes · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-12-review](../../architecture/ARQ-12-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
