# SPEC-071 — L11 · Controle de versão dos modelos de IA

```yaml
{
  "id": "SPEC-071",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-071.md",
    "docs/adr/ADR-072.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai"
  ],
  "tarefas": {
    "TASK-0071": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L11"
  ],
  "requisitos": {
    "FR-001": "Controle de versão dos modelos de IA"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Repetir avaliação após troca de modelo.",
      "esperado": "Revisão rastreável ou exceção autorizada dentro da validade."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L11. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Inventário de revisões por execução e verificação das exceções por tarefa e da vigência em cada tentativa

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0071** — Conferir o relatório no ponto do backlog indicado para L11. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-071](../../adr/ADR-071.md) · [ADR-072](../../adr/ADR-072.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
