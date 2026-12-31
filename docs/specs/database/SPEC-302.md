# SPEC-302 — MD-02 · Vínculos e acesso a recursos restritos

```yaml
{
  "id": "SPEC-302",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/02-acesso.md",
    "docs/adr/ADR-004.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-176.md",
    "docs/adr/ADR-182.md",
    "docs/adr/ADR-183.md",
    "docs/adr/ADR-188.md",
    "docs/adr/ADR-203.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-218.md",
    "docs/architecture/ARQ-02-backend.md",
    "docs/features/FEATURE-30.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/03-papeis-sessoes.md",
    "docs/data-model/19-auditoria.md",
    "docs/contracts/05-sessoes.md",
    "docs/ux/23-acesso.md",
    "docs/ux/27-exclusao-espacos.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0302": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-02"
  ],
  "requisitos": {
    "FR-001": "Usar financial.account_readers, financial.crypto_wallet_readers, planning.project_readers e documents.document_readers apenas para consulta restrita. Identity mantém o vínculo. Cada domínio mantém a relação com seu recurso. A referência entre schemas não autoriza escrita em outro domínio. Coordenar encerramentos pelos contratos públicos.",
    "FR-002": "Verificar o limite da decisão MD-02."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Vínculos e acesso a recursos restritos no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Na UX-23, cada domínio mantém uma prévia temporária por tipo de recurso. Registrar id, workspace_id, vínculo do autor e identificador do recurso em UUID, versão de acesso BIGINT positiva, modalidade, vínculos analisados, versões das permissões e expires_at TIMESTAMPTZ. Usar referências compostas no mesmo espaço e indexar vencimento para descarte. Não copiar conteúdo do recurso. Ao confirmar, atualizar a versão de acesso, encerrar seleções removidas, registrar novas concessões e consumir a prévia atomicamente com o recibo da intenção. Manter a auditoria independente do descarte."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reutilizar conexão após revogação.",
      "esperado": "Não há leitura pelo contexto anterior."
    }
  }
}
```

## Objetivo e limites

Verificar Vínculos e acesso a recursos restritos conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Usar financial.account_readers, financial.crypto_wallet_readers, planning.project_readers e documents.document_readers apenas para consulta restrita. Identity mantém o vínculo. Cada domínio mantém a relação com seu recurso. A referência entre schemas não autoriza escrita em outro domínio. Coordenar encerramentos pelos contratos públicos.

Na UX-23, cada domínio mantém uma prévia temporária por tipo de recurso. Registrar id, workspace_id, vínculo do autor e identificador do recurso em UUID, versão de acesso BIGINT positiva, modalidade, vínculos analisados, versões das permissões e expires_at TIMESTAMPTZ. Usar referências compostas no mesmo espaço e indexar vencimento para descarte. Não copiar conteúdo do recurso. Ao confirmar, atualizar a versão de acesso, encerrar seleções removidas, registrar novas concessões e consumir a prévia atomicamente com o recibo da intenção. Manter a auditoria independente do descarte.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0302** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [02-acesso](../../data-model/02-acesso.md) · [ADR-004](../../adr/ADR-004.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-176](../../adr/ADR-176.md) · [ADR-182](../../adr/ADR-182.md) · [ADR-183](../../adr/ADR-183.md) · [ADR-188](../../adr/ADR-188.md) · [ADR-203](../../adr/ADR-203.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-218](../../adr/ADR-218.md) · [ARQ-02-backend](../../architecture/ARQ-02-backend.md) · [FEATURE-30](../../features/FEATURE-30.md) · [01-chaves](../../data-model/01-chaves.md) · [03-papeis-sessoes](../../data-model/03-papeis-sessoes.md) · [19-auditoria](../../data-model/19-auditoria.md) · [05-sessoes](../../contracts/05-sessoes.md) · [23-acesso](../../ux/23-acesso.md) · [27-exclusao-espacos](../../ux/27-exclusao-espacos.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
