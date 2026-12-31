# SPEC-547 — Fronteira de financiamentos e investimentos futuros

```yaml
{
  "id": "SPEC-547",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-047.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0547": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-047"
  ],
  "requisitos": {
    "FR-001": "ADR-047 · A V1.0 preserva a possibilidade de associar operações existentes a contratos e ativos futuros. A FEATURE 10 e a FEATURE 11 continuam adiadas. Parcelas de financiamento podem ser registradas como compromissos comuns. Esta decisão documenta regras de integração sem antecipar tabelas, serviços ou cálculos especializados."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Integração futura de financiamentos e investimentos.",
      "esperado": "Vincular ao contrato uma parcela já paga de R$ 1.000. Com R$ 800 de principal e R$ 200 de juros comprovados, o extrato continua com uma única saída de R$ 1.000."
    }
  },
  "arquiteturas": [
    "ARQ-05.28"
  ]
}
```

## Objetivo e limites

Verificar as decisões de fronteira de financiamentos e investimentos futuros. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-047 · Comprar dez unidades a R$ 50, sem taxas. A conta de origem registra uma saída de R$ 500. A R$ 55 por unidade, a posição vale R$ 550. A diferença de R$ 50 não gera entrada de caixa.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0547** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-047](../../adr/ADR-047.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
