# SPEC-313 — MD-13 · Metadados por tipo de documento

```yaml
{
  "id": "SPEC-313",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/13-metadados.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-123.md",
    "docs/adr/ADR-124.md",
    "docs/adr/ADR-131.md",
    "docs/adr/ADR-133.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/ux/16-comprovantes.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0313": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-13"
  ],
  "requisitos": {
    "FR-001": "Manter em colunas os dados de controle, identidade, acesso, versão e origem. Reservar JSONB aos metadados variáveis conforme a ARQ-04. Validar cada extração no servidor contra a versão do esquema vinculada à execução. A configuração do perfil controla nomes, tipos, obrigatoriedade, unidades e validações. Um novo esquema não modifica leituras anteriores.",
    "FR-002": "Verificar o limite da decisão MD-13."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Metadados por tipo de documento no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No schema documents, usar id UUID e as chaves compostas para dados de workspace. Distinguir o catálogo administrativo dos registros privados."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Consultar metadado de arquivo privado de outro espaço.",
      "esperado": "Nenhum detalhe retorna."
    }
  }
}
```

## Objetivo e limites

Verificar Metadados por tipo de documento conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Manter em colunas os dados de controle, identidade, acesso, versão e origem. Reservar JSONB aos metadados variáveis conforme a ARQ-04. Validar cada extração no servidor contra a versão do esquema vinculada à execução. A configuração do perfil controla nomes, tipos, obrigatoriedade, unidades e validações. Um novo esquema não modifica leituras anteriores.

No schema documents, usar id UUID e as chaves compostas para dados de workspace. Distinguir o catálogo administrativo dos registros privados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0313** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [13-metadados](../../data-model/13-metadados.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-123](../../adr/ADR-123.md) · [ADR-124](../../adr/ADR-124.md) · [ADR-131](../../adr/ADR-131.md) · [ADR-133](../../adr/ADR-133.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [16-comprovantes](../../ux/16-comprovantes.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
