# SPEC-510 — Provedores e avaliação de embeddings

```yaml
{
  "id": "SPEC-510",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-010.md",
    "docs/architecture/ARQ-01-solution.md",
    "docs/adr/ADR-011.md",
    "docs/adr/ADR-012.md",
    "docs/ai/STRATEGY.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md",
    "docs/architecture/ARQ-02-backend.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0510": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-010",
    "ADR-011",
    "ADR-012"
  ],
  "requisitos": {
    "FR-001": "ADR-010 · Separar provedores de modelos e embeddings por portas explícitas. A aplicação controla a orquestração.",
    "FR-002": "ADR-011 · Priorizar suporte ao Bedrock em produção sem fixar modelo generativo.",
    "FR-003": "ADR-012 · Condicionar o dimensionamento do BGE-M3 ao benchmark da REV-09."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Abstração de provedores de IA.",
      "esperado": "Substituir o adaptador por provedor simulado indisponível. A operação manual continua executável."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Amazon Bedrock como provedor prioritário.",
      "esperado": "Carregar configuração local sem credenciais AWS. Não há inferência ou dependência obrigatória para iniciar."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Conferir o limite vigente de ADR-012.",
      "esperado": "Comparar qualidade, latência, memória e custo no corpus de referência. Não declarar capacidade antes de medir."
    }
  },
  "arquiteturas": [
    "ARQ-02",
    "ARQ-01"
  ]
}
```

## Objetivo e limites

Verificar as decisões de provedores e avaliação de embeddings. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0510** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-010](../../adr/ADR-010.md) · [ARQ-01-solution](../../architecture/ARQ-01-solution.md) · [ADR-011](../../adr/ADR-011.md) · [ADR-012](../../adr/ADR-012.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md) · [ARQ-02-backend](../../architecture/ARQ-02-backend.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
