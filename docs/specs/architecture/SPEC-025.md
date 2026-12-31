# SPEC-025 — ARQ-05 · Motor financeiro

```yaml
{
  "id": "SPEC-025",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-05-financial.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-05-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial"
  ],
  "tarefas": {
    "TASK-0025": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-05"
  ],
  "requisitos": {
    "FR-001": "Balancear cada moeda no livro único do espaço."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Reverter uma transferência com tarifa e reconstruir saldos.",
      "esperado": "Efeito líquido coerente com a reversão autorizada e histórico intacto."
    }
  }
}
```

## Objetivo e limites

Balancear cada moeda no livro único do espaço. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-513 · Partidas, livro e reconstrução de saldos
- SPEC-520 · Datas, estados, correção e conciliação
- SPEC-526 · Recorrência, cartão, parcelas e baixas
- SPEC-530 · Moedas, avaliação e precisão monetária
- SPEC-538 · Componentes, reservas e controle de escrita
- SPEC-545 · Vínculos de planejamento e propostas
- SPEC-547 · Fronteira de financiamentos e investimentos futuros
- SPEC-548 · Calendário financeiro
- SPEC-549 · Posições, trânsito e preços de criptoativos

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0025** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.

Fontes · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-05-review](../../architecture/ARQ-05-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
