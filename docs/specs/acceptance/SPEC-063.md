# SPEC-063 — L03 · Permissões por recurso individual

```yaml
{
  "id": "SPEC-063",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-176.md",
    "docs/adr/ADR-177.md",
    "docs/adr/ADR-178.md",
    "docs/adr/ADR-179.md",
    "docs/adr/ADR-180.md",
    "docs/adr/ADR-181.md",
    "docs/adr/ADR-182.md",
    "docs/adr/ADR-183.md",
    "docs/adr/ADR-184.md",
    "docs/adr/ADR-185.md",
    "docs/adr/ADR-186.md",
    "docs/adr/ADR-187.md",
    "docs/adr/ADR-188.md",
    "docs/adr/ADR-189.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security"
  ],
  "tarefas": {
    "TASK-0063": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L03"
  ],
  "requisitos": {
    "FR-001": "Permissões por recurso individual"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Revogar um recurso mantendo o workspace.",
      "esperado": "Leitura, escrita, busca e tarefas perdem acesso ao recurso."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L03. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Verificar privacidade inicial no cadastro e na importação e seleção e revogação por recurso também em buscas, indicadores, respostas da IA e tarefas enfileiradas. Conferir limites e revogação da delegação e ausência de reativação automática após perda de permissão. Verificar aceitação e revalidação do titular em rotinas automáticas e renovação da aceitação por mudança de escopo. Conferir o isolamento da versão em execução durante a espera e a concorrência entre substituição e aceite. Validar a nova seleção após retorno por convite e a revalidação após suspensão temporária. Conferir o aceite da transferência de projeto e a preservação das permissões dos recursos vinculados e os limites de consulta durante a pendência de titularidade. Testar a separação entre solicitante e aprovador na regularização e a validade da indicação prévia de sucessor. Validar a revogação da edição antes do salvamento e a separação entre previsto e realizado e a confirmação dos editores após troca de titular

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0063** — Conferir o relatório no ponto do backlog indicado para L03. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-176](../../adr/ADR-176.md) · [ADR-177](../../adr/ADR-177.md) · [ADR-178](../../adr/ADR-178.md) · [ADR-179](../../adr/ADR-179.md) · [ADR-180](../../adr/ADR-180.md) · [ADR-181](../../adr/ADR-181.md) · [ADR-182](../../adr/ADR-182.md) · [ADR-183](../../adr/ADR-183.md) · [ADR-184](../../adr/ADR-184.md) · [ADR-185](../../adr/ADR-185.md) · [ADR-186](../../adr/ADR-186.md) · [ADR-187](../../adr/ADR-187.md) · [ADR-188](../../adr/ADR-188.md) · [ADR-189](../../adr/ADR-189.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
