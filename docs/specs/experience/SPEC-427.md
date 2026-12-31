# SPEC-427 — UX-27 · Prazo operacional para exclusão de espaços

```yaml
{
  "id": "SPEC-427",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/27-exclusao-espacos.md",
    "docs/adr/ADR-211.md",
    "docs/adr/ADR-214.md",
    "docs/adr/ADR-215.md",
    "docs/adr/ADR-216.md",
    "docs/adr/ADR-217.md",
    "docs/adr/ADR-218.md",
    "docs/adr/ADR-223.md",
    "docs/features/FEATURE-30.md",
    "docs/data-model/02-acesso.md",
    "docs/contracts/05-sessoes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0427": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-27"
  ],
  "requisitos": {
    "FR-001": "Concluir e verificar a remoção dos dados ativos sem retenção aprovada em 24 horas corridas desde a confirmação. Medir a meta em ambiente de teste com carga mista antes de assumir um compromisso público. Nenhuma opção cria prazo de arrependimento ou autoriza ampliar infraestrutura. A desativação reversível permanece separada.",
    "FR-002": "Verificar o limite da decisão UX-27."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Prazo operacional para exclusão de espaços no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Antes de confirmar, informar ao proprietário atual que o acesso será encerrado imediatamente, explicar o impacto nos membros e distinguir dados ativos, retenções e cópias de recuperação. Revalidar a titularidade na confirmação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Excluir espaço ainda presente em backup.",
      "esperado": "Não prometer remoção física antecipada."
    }
  }
}
```

## Objetivo e limites

Verificar Prazo operacional para exclusão de espaços conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Concluir e verificar a remoção dos dados ativos sem retenção aprovada em 24 horas corridas desde a confirmação. Medir a meta em ambiente de teste com carga mista antes de assumir um compromisso público. Nenhuma opção cria prazo de arrependimento ou autoriza ampliar infraestrutura. A desativação reversível permanece separada.

Antes de confirmar, informar ao proprietário atual que o acesso será encerrado imediatamente, explicar o impacto nos membros e distinguir dados ativos, retenções e cópias de recuperação. Revalidar a titularidade na confirmação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0427** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [27-exclusao-espacos](../../ux/27-exclusao-espacos.md) · [ADR-211](../../adr/ADR-211.md) · [ADR-214](../../adr/ADR-214.md) · [ADR-215](../../adr/ADR-215.md) · [ADR-216](../../adr/ADR-216.md) · [ADR-217](../../adr/ADR-217.md) · [ADR-218](../../adr/ADR-218.md) · [ADR-223](../../adr/ADR-223.md) · [FEATURE-30](../../features/FEATURE-30.md) · [02-acesso](../../data-model/02-acesso.md) · [05-sessoes](../../contracts/05-sessoes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
