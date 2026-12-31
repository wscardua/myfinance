# SPEC-309 — MD-09 · Contas a pagar e a receber

```yaml
{
  "id": "SPEC-309",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/data-model/09-compromissos.md",
    "docs/adr/ADR-022.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-025.md",
    "docs/adr/ADR-027.md",
    "docs/adr/ADR-028.md",
    "docs/adr/ADR-029.md",
    "docs/adr/ADR-032.md",
    "docs/adr/ADR-038.md",
    "docs/adr/ADR-044.md",
    "docs/features/FEATURE-08.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/06-precisao.md",
    "docs/contracts/09-liquidacoes.md",
    "docs/ux/08-diferenca.md",
    "docs/data-model/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0309": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "MD-09"
  ],
  "requisitos": {
    "FR-001": "Reunir contas a pagar e a receber em commitments. Manter liquidações e alocações em tabelas próprias. Usar valores positivos e direção explícita. Distinguir os estados de compromisso, liquidação e conciliação. Não compensar automaticamente pagamentos com recebimentos.",
    "FR-002": "Verificar o limite da decisão MD-09."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Contas a pagar e a receber no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Financial mantém as tabelas no schema financial. Cada linha tem id UUID como chave primária e workspace_id UUID obrigatório. Seguir a MD-01 nas referências e a MD-06 nos valores. Os campos abaixo são obrigatórios salvo indicação contrária."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Baixar apenas parte da obrigação.",
      "esperado": "Residual permanece aberto."
    }
  }
}
```

## Objetivo e limites

Verificar Contas a pagar e a receber conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Reunir contas a pagar e a receber em commitments. Manter liquidações e alocações em tabelas próprias. Usar valores positivos e direção explícita. Distinguir os estados de compromisso, liquidação e conciliação. Não compensar automaticamente pagamentos com recebimentos.

Financial mantém as tabelas no schema financial. Cada linha tem id UUID como chave primária e workspace_id UUID obrigatório. Seguir a MD-01 nas referências e a MD-06 nos valores. Os campos abaixo são obrigatórios salvo indicação contrária.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0309** — Verificar backend/migrations, modelos SQLAlchemy e repositórios do proprietário. Comparar restrições e índices no catálogo PostgreSQL antes e após a migração.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [09-compromissos](../../data-model/09-compromissos.md) · [ADR-022](../../adr/ADR-022.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-025](../../adr/ADR-025.md) · [ADR-027](../../adr/ADR-027.md) · [ADR-028](../../adr/ADR-028.md) · [ADR-029](../../adr/ADR-029.md) · [ADR-032](../../adr/ADR-032.md) · [ADR-038](../../adr/ADR-038.md) · [ADR-044](../../adr/ADR-044.md) · [FEATURE-08](../../features/FEATURE-08.md) · [01-chaves](../../data-model/01-chaves.md) · [06-precisao](../../data-model/06-precisao.md) · [09-liquidacoes](../../contracts/09-liquidacoes.md) · [08-diferenca](../../ux/08-diferenca.md) · [REVIEW](../../data-model/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
