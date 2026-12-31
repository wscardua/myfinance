# SPEC-027 — ARQ-07 · Memória e personalização

```yaml
{
  "id": "SPEC-027",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-07-memory.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-07-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0027": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-07"
  ],
  "requisitos": {
    "FR-001": "Limitar memória por pessoa, espaço, fonte e finalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Mudar o contexto de uma sugestão e revogar a fonte anterior.",
      "esperado": "Nenhum padrão privado aparece no novo contexto."
    }
  }
}
```

## Objetivo e limites

Limitar memória por pessoa, espaço, fonte e finalidade. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-591 · Memória pessoal e preferências
- SPEC-599 · Inferência de padrões e suspensão
- SPEC-606 · Compras, privacidade e amostras

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0027** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ARQ-07-memory](../../architecture/ARQ-07-memory.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-07-review](../../architecture/ARQ-07-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
