# SPEC-066 — L06 · Políticas de privacidade por funcionalidade de IA

```yaml
{
  "id": "SPEC-066",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-067.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-224.md",
    "docs/adr/ADR-225.md",
    "docs/adr/ADR-226.md",
    "docs/adr/ADR-227.md",
    "docs/adr/ADR-228.md",
    "docs/adr/ADR-229.md",
    "docs/adr/ADR-230.md",
    "docs/adr/ADR-234.md",
    "docs/adr/ADR-235.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0066": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L06"
  ],
  "requisitos": {
    "FR-001": "Políticas de privacidade por funcionalidade de IA"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Capturar a carga sintética enviada ao provedor por finalidade.",
      "esperado": "Nenhum campo proibido pela matriz de privacidade é transmitido."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L06. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Detalhar a matriz aprovada por recurso, tarefa, ferramenta e provedor e verificar os envios e controles inclusive em rotas alternativas. Verificar acesso exclusivo do administrador geral responsável pelo caso, revogação com ou sem retirada do voto e auditoria. Verificar a eliminação após revogação em falhas e restaurações. Validar o encerramento ou limite de 30 dias inclusive em reaberturas. Conferir o contexto mínimo da configuração inicial e a continuidade sem IA externa. Verificar explicações de gastos sem envio de valores em todas as rotas. Conferir motivos de total parcial sem identificar ou contar ativos. Verificar exclusividade do administrador geral no feedback e isolamento de sugestões e suporte. Validar autoria, histórico e permissões da central sem expor dados do workspace

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0066** — Conferir o relatório no ponto do backlog indicado para L06. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-067](../../adr/ADR-067.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-224](../../adr/ADR-224.md) · [ADR-225](../../adr/ADR-225.md) · [ADR-226](../../adr/ADR-226.md) · [ADR-227](../../adr/ADR-227.md) · [ADR-228](../../adr/ADR-228.md) · [ADR-229](../../adr/ADR-229.md) · [ADR-230](../../adr/ADR-230.md) · [ADR-234](../../adr/ADR-234.md) · [ADR-235](../../adr/ADR-235.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
