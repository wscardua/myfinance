# SPEC-003 — PostgreSQL isolado e controle de acesso

```yaml
{
  "id": "SPEC-003",
  "versao": "0.1.0",
  "estado": "revisao",
  "entrega": "V0.1",
  "fontes": [
    "docs/architecture/ARQ-04-data.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/02-acesso.md",
    "docs/data-model/03-papeis-sessoes.md",
    "docs/adr/ADR-004.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "ci/README.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0003": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Aplicar migrações de forma reproduzível.",
    "FR-002": "Impedir vazamento no pool.",
    "FR-003": "Isolar recursos no mesmo espaço.",
    "FR-004": "Reverter gravação interrompida."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Executar upgrade head duas vezes em banco vazio, depois consultar a revisão.",
      "esperado": "Uma revisão vigente, sem duplicação. Papel da aplicação não altera esquema."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "No mesmo socket consultar A, concluir a transação e reutilizar a conexão para B. Tentar ler e atualizar A.",
      "esperado": "B não lê nem muda A. Sem contexto válido nenhum dado privado é acessível."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Conceder apenas participação no espaço a outro usuário e consultar objeto privado de A.",
      "esperado": "O recurso continua oculto. Chave estrangeira cruzando espaços é recusada."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Falhar após gravar o primeiro de dois registros relacionados.",
      "esperado": "Rollback remove ambos. A próxima transação não herda contexto."
    }
  }
}
```

## Objetivo e limites

Preparar SQLAlchemy, Alembic e PostgreSQL exclusivo dos testes. Sem dados financeiros reais.

## Fluxo e invariantes

Separar proprietário de migração e papel de execução sem BYPASSRLS. Definir o contexto da transação a partir da sessão validada. Conferir chaves compostas de workspace e política por recurso.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-301](../database/SPEC-301.md) · [SPEC-302](../database/SPEC-302.md) · [SPEC-303](../database/SPEC-303.md)

## Impacto e execução

Depende de [SPEC-001](SPEC-001.md).

**TASK-0003** — Criar backend/migrations e testes de integração com dois usuários, dois espaços e um recurso privado. Recusar DSN fora do ambiente descartável antes de qualquer DDL.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [01-chaves](../../data-model/01-chaves.md) · [02-acesso](../../data-model/02-acesso.md) · [03-papeis-sessoes](../../data-model/03-papeis-sessoes.md) · [ADR-004](../../adr/ADR-004.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [README](../../../ci/README.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
