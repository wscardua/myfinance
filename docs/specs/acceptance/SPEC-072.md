# SPEC-072 — L12 · Indisponibilidade de dependências externas

```yaml
{
  "id": "SPEC-072",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-149.md",
    "docs/adr/ADR-150.md",
    "docs/adr/ADR-151.md",
    "docs/architecture/ARQ-09-events.md",
    "docs/architecture/ARQ-12-operations.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "async"
  ],
  "tarefas": {
    "TASK-0072": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L12"
  ],
  "requisitos": {
    "FR-001": "Indisponibilidade de dependências externas"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Perder resposta de integração sem idempotência comprovada.",
      "esperado": "Resultado incerto não dispara nova escrita cega."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L12. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Cenários de falha e recuperação por integração, incluindo resultados incertos e prevenção de reenvios indevidos e pausa seletiva e retomada gradual, com reinícios e respostas tardias

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0072** — Conferir o relatório no ponto do backlog indicado para L12. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-149](../../adr/ADR-149.md) · [ADR-150](../../adr/ADR-150.md) · [ADR-151](../../adr/ADR-151.md) · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
