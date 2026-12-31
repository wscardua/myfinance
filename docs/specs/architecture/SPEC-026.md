# SPEC-026 — ARQ-06 · Arquitetura de inteligência artificial

```yaml
{
  "id": "SPEC-026",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-06-ai.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-06-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0026": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-06"
  ],
  "requisitos": {
    "FR-001": "Separar interpretação de confirmação financeira."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Solicitar mudança ao assistente sem confirmar a prévia.",
      "esperado": "Nenhuma gravação financeira pela ferramenta."
    }
  }
}
```

## Objetivo e limites

Separar interpretação de confirmação financeira. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-556 · Orquestração e seleção de modelos
- SPEC-561 · Consumo, limites e ferramentas
- SPEC-566 · Privacidade e continuidade manual
- SPEC-571 · Avaliação e regressão dos modelos
- SPEC-577 · Evidências e explicações do assistente
- SPEC-586 · Interfaces, fontes externas e controles de IA

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0026** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-06-review](../../architecture/ARQ-06-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
