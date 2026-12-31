# SPEC-029 — ARQ-09 · Eventos e processamento assíncrono

```yaml
{
  "id": "SPEC-029",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-09-events.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-09-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "async"
  ],
  "tarefas": {
    "TASK-0029": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-09"
  ],
  "requisitos": {
    "FR-001": "Persistir trabalho e controlar efeitos por consumidor."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Parar após o commit e antes da confirmação da entrega.",
      "esperado": "Reentrega não duplica o efeito."
    }
  }
}
```

## Objetivo e limites

Persistir trabalho e controlar efeitos por consumidor. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-644 · Ordenação, entrega e atomicidade
- SPEC-650 · Falhas, reservas e cancelamento
- SPEC-656 · Capacidade e revisão de trabalhos
- SPEC-662 · Agendamento e retomada
- SPEC-668 · Reprocessamento e monitoramento

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0029** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [ARQ-09-events](../../architecture/ARQ-09-events.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-09-review](../../architecture/ARQ-09-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
