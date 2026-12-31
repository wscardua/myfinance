# SPEC-074 — L14 · Exclusão e desativação coordenada de workspaces

```yaml
{
  "id": "SPEC-074",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-211.md",
    "docs/adr/ADR-212.md",
    "docs/adr/ADR-213.md",
    "docs/adr/ADR-214.md",
    "docs/adr/ADR-215.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-217.md",
    "docs/adr/ADR-218.md",
    "docs/adr/ADR-219.md",
    "docs/adr/ADR-220.md",
    "docs/adr/ADR-221.md",
    "docs/adr/ADR-222.md",
    "docs/adr/ADR-223.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0074": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L14"
  ],
  "requisitos": {
    "FR-001": "Exclusão e desativação coordenada de workspaces"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Restaurar cópia anterior à exclusão de espaço.",
      "esperado": "Exclusão reaplicada antes de liberar leitura, automação ou recuperação."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L14. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Ações separadas. Delegação de desativação e reativação. Retomada após revisão. Exclusão exclusiva do proprietário. Verificação por domínio e etapa. Retenção por categoria e finalidade. Verificação automática na restauração. Retenção vinculada às cópias recuperáveis. Exclusão guiada da conta. Validar titularidades pendentes e concorrência entre aceite e cancelamento. Verificar confirmação final e novas titularidades. Validar o vencimento do pedido sem exclusão da conta após 168 horas corridas. Verificar a janela móvel de 30 dias, incluindo versões de arquivos, snapshots e restaurações em curso. Detalhar armazenamento e comprovação das dependências do registro, justificativas e prazos das demais categorias. Validar a retenção da auditoria por finalidade e comprovar o descarte inclusive em restaurações. Ensaiar a meta interna de 24 horas sob carga mista, incluindo atraso e retenção simultâneos. Validar a remoção de arquivos, índices e memórias

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0074** — Conferir o relatório no ponto do backlog indicado para L14. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-211](../../adr/ADR-211.md) · [ADR-212](../../adr/ADR-212.md) · [ADR-213](../../adr/ADR-213.md) · [ADR-214](../../adr/ADR-214.md) · [ADR-215](../../adr/ADR-215.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-217](../../adr/ADR-217.md) · [ADR-218](../../adr/ADR-218.md) · [ADR-219](../../adr/ADR-219.md) · [ADR-220](../../adr/ADR-220.md) · [ADR-221](../../adr/ADR-221.md) · [ADR-222](../../adr/ADR-222.md) · [ADR-223](../../adr/ADR-223.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
