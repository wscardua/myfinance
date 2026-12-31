# SPEC-067 — L07 · Fusos horários e localização

```yaml
{
  "id": "SPEC-067",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-048.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial"
  ],
  "tarefas": {
    "TASK-0067": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L07"
  ],
  "requisitos": {
    "FR-001": "Fusos horários e localização"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Trocar o fuso visual próximo à meia-noite.",
      "esperado": "Data de efeito civil preservada e corte financeiro respeitado."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L07. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Verificar no produto os casos do ADR-048 de virada de mês, mudança de fuso e horário de verão

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0067** — Conferir o relatório no ponto do backlog indicado para L07. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-048](../../adr/ADR-048.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
