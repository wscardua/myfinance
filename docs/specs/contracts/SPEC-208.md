# SPEC-208 — PB-08 · Conciliação de múltiplos movimentos

```yaml
{
  "id": "SPEC-208",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/08-conciliacao.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-025.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-044.md",
    "docs/features/FEATURE-18.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/06-operacoes.md",
    "docs/ux/07-conciliacao.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0208": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-08"
  ],
  "requisitos": {
    "FR-001": "Gravar todas as alocações revisadas de um grupo na mesma transação.",
    "FR-002": "Verificar o limite da decisão PB-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Conciliação de múltiplos movimentos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Confirmar cada grupo revisado em uma única transação. Tratar como grupo os vínculos revisados em conjunto que compartilham evidências ou movimentos, inclusive por dependência indireta. Separar grupos independentes. Uma alocação parcial intencional continua permitida. Uma falha impede todos os efeitos do grupo enviado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Invalidar uma alocação do grupo.",
      "esperado": "Nenhuma alocação do grupo é confirmada."
    }
  }
}
```

## Objetivo e limites

Verificar Conciliação de múltiplos movimentos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Confirmar cada grupo revisado em uma única transação. Tratar como grupo os vínculos revisados em conjunto que compartilham evidências ou movimentos, inclusive por dependência indireta. Separar grupos independentes. Uma alocação parcial intencional continua permitida. Uma falha impede todos os efeitos do grupo enviado.

Usar chamadas unárias de ReconciliationService com os tipos comuns. Campos obrigatórios salvo indicação contrária.

**Amostra de mensagens da referência**

- GetReconciliationSuggestions · 1 · workspace_id e 2 · evidence_id strings UUID, 3 · evidence_version int64 positiva · Retornar ReconciliationSuggestions após verificar acesso e versão.
- ReconciliationSuggestions · 1 · alternatives repeated ReconciliationSuggestion · Lista vazia permite seguir pela busca manual.
- ReconciliationSuggestion · 1 · allocations repeated Allocation, 2 · reasons repeated string, 3 · residuals repeated ReconciliationResidual · Uma combinação por alternativa. Incluir motivos seguros e valores que restariam após aplicar somente essa combinação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0208** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [08-conciliacao](../../contracts/08-conciliacao.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-025](../../adr/ADR-025.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-044](../../adr/ADR-044.md) · [FEATURE-18](../../features/FEATURE-18.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [06-operacoes](../../contracts/06-operacoes.md) · [07-conciliacao](../../ux/07-conciliacao.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
