# SPEC-061 — L01 · Funcionamento sem IA externa

```yaml
{
  "id": "SPEC-061",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-069.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai"
  ],
  "tarefas": {
    "TASK-0061": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L01"
  ],
  "requisitos": {
    "FR-001": "Funcionamento sem IA externa"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Desconectar o provedor de IA durante operação manual.",
      "esperado": "Consulta e escrita determinísticas continuam funcionando."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L01. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Teste de funções determinísticas e continuidade manual com LLM indisponível

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0061** — Conferir o relatório no ponto do backlog indicado para L01. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-069](../../adr/ADR-069.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
