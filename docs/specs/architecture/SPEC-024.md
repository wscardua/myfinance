# SPEC-024 — ARQ-04 · Arquitetura de dados

```yaml
{
  "id": "SPEC-024",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-04-data.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0024": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-04"
  ],
  "requisitos": {
    "FR-001": "Isolar schemas, RLS e outbox transacional."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Abortar gravação de fato e evento e reutilizar conexão em outro espaço.",
      "esperado": "Nenhum evento órfão ou leitura cruzada."
    }
  }
}
```

## Objetivo e limites

Isolar schemas, RLS e outbox transacional. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- Uma instância PostgreSQL e um banco da aplicação por ambiente.
- Schemas separados por domínio.
- Multitenancy por workspace.
- Row-Level Security.
- Padronização de tipos e identificadores.
- Modelagem predominantemente relacional.
- Memória de IA estruturada.
- Registro de consumo de IA.
- Armazenamento documental híbrido.
- Busca híbrida com BGE-M3 e pgvector.
- Fila persistente no PostgreSQL.
- Transactional Outbox.
- Agregações analíticas reconstruíveis.
- Índices orientados às consultas.
- Migrações controladas com Alembic.
- Auditoria e políticas de retenção.
- Backup e recuperação coordenados.

Decisões vinculadas · [SPEC-501](SPEC-501.md) · [SPEC-505](../operations/SPEC-505.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0024** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
