# SPEC-301 — MD-01 · Chaves e integridade por workspace

```yaml
{
  "id": "SPEC-301",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/01-chaves.md",
    "docs/adr/ADR-004.md",
    "docs/adr/ADR-133.md",
    "docs/adr/ADR-174.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0301": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-01"
  ],
  "requisitos": {
    "FR-001": "Usar UUID como chave primária individual estável. Incluir workspace_id nas chaves estrangeiras entre entidades do mesmo espaço e garantir UNIQUE (workspace_id, id) no destino dessas referências. Usar referências obrigatórias não nulas. Não criar o índice único adicional em tabelas sem referência que o exija. O UUID isolado nunca concede acesso.",
    "FR-002": "Verificar o limite da decisão MD-01."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Chaves e integridade por workspace no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "O exemplo cobre apenas o vínculo entre versão e documento. A seleção da versão de referência exige ainda garantir que a versão pertença ao documento escolhido. Preservar os perfis por tipo e a autorização do recurso independentemente da conta vinculada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Referenciar documento de B a partir de A.",
      "esperado": "A chave composta recusa o vínculo."
    }
  }
}
```

## Objetivo e limites

Verificar Chaves e integridade por workspace conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Usar UUID como chave primária individual estável. Incluir workspace_id nas chaves estrangeiras entre entidades do mesmo espaço e garantir UNIQUE (workspace_id, id) no destino dessas referências. Usar referências obrigatórias não nulas. Não criar o índice único adicional em tabelas sem referência que o exija. O UUID isolado nunca concede acesso.

O exemplo cobre apenas o vínculo entre versão e documento. A seleção da versão de referência exige ainda garantir que a versão pertença ao documento escolhido. Preservar os perfis por tipo e a autorização do recurso independentemente da conta vinculada.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0301** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [01-chaves](../../data-model/01-chaves.md) · [ADR-004](../../adr/ADR-004.md) · [ADR-133](../../adr/ADR-133.md) · [ADR-174](../../adr/ADR-174.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
