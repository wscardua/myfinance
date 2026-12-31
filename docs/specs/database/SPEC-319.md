# SPEC-319 — MD-19 · Auditoria e retenção

```yaml
{
  "id": "SPEC-319",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/19-auditoria.md",
    "docs/adr/ADR-215.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-218.md",
    "docs/adr/ADR-224.md",
    "docs/adr/ADR-226.md",
    "docs/architecture/ARQ-04-data.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/features/FEATURE-31.md",
    "docs/ux/29-auditoria.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0319": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-19"
  ],
  "requisitos": {
    "FR-001": "Cada domínio identifica os fatos auditáveis pelo contrato público de Administration, conforme a REV-03. Registrar alterações locais críticas na mesma transação do fato. Distinguir tentativas negadas de operações efetivadas. Preservar a fila de entregas separada da trilha de auditoria.",
    "FR-002": "Verificar o limite da decisão MD-19."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Auditoria e retenção no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Em administration.audit_events, exigir os campos abaixo, salvo as exceções indicadas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Auditar falha de acesso.",
      "esperado": "Registro não contém credencial ou carga privada."
    }
  }
}
```

## Objetivo e limites

Verificar Auditoria e retenção conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Cada domínio identifica os fatos auditáveis pelo contrato público de Administration, conforme a REV-03. Registrar alterações locais críticas na mesma transação do fato. Distinguir tentativas negadas de operações efetivadas. Preservar a fila de entregas separada da trilha de auditoria.

Em administration.audit_events, exigir os campos abaixo, salvo as exceções indicadas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0319** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [19-auditoria](../../data-model/19-auditoria.md) · [ADR-215](../../adr/ADR-215.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-218](../../adr/ADR-218.md) · [ADR-224](../../adr/ADR-224.md) · [ADR-226](../../adr/ADR-226.md) · [ARQ-04-data](../../architecture/ARQ-04-data.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [FEATURE-31](../../features/FEATURE-31.md) · [29-auditoria](../../ux/29-auditoria.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
