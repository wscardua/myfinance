# SPEC-064 — L04 · Versionamento de configurações críticas

```yaml
{
  "id": "SPEC-064",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-143.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0064": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L04"
  ],
  "requisitos": {
    "FR-001": "Versionamento de configurações críticas"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Ativar e reverter configuração entre execuções.",
      "esperado": "Cada resultado identifica a versão aplicada."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L04. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Rastreio de execução até as versões usadas, incluindo mudança e reversão da estratégia de busca com índice compatível

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0064** — Conferir o relatório no ponto do backlog indicado para L04. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-143](../../adr/ADR-143.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
