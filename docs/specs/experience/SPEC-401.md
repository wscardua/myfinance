# SPEC-401 — UX-01 · Área de trabalho para ações frequentes

```yaml
{
  "id": "SPEC-401",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/01-area-de-trabalho.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-268.md",
    "docs/adr/ADR-323.md",
    "docs/adr/ADR-345.md",
    "docs/adr/ADR-350.md",
    "docs/features/FEATURE-03.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/20-solicitacoes.md",
    "docs/ux/02-densidade.md",
    "docs/ux/38-cadastros.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0401": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-01"
  ],
  "requisitos": {
    "FR-001": "Abrir a tarefa à direita da lista quando houver espaço. Ocupar a área inteira em largura reduzida ou por escolha do usuário.",
    "FR-002": "Verificar o limite da decisão UX-01."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Área de trabalho para ações frequentes no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Aplicar inicialmente aos dois fluxos do ADR-350. No desktop, preservar a navegação por tarefa e a proteção dos valores. No portal, manter o atendimento direto. O painel de solicitações do usuário continua com a regra já aprovada. Operações extensas, como conciliação de extratos, terão especificação própria."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Redimensionar com formulário em edição.",
      "esperado": "Preservar foco, privacidade e preenchimento."
    }
  }
}
```

## Objetivo e limites

Verificar Área de trabalho para ações frequentes conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Aplicar inicialmente aos dois fluxos do ADR-350. No desktop, preservar a navegação por tarefa e a proteção dos valores. No portal, manter o atendimento direto. O painel de solicitações do usuário continua com a regra já aprovada. Operações extensas, como conciliação de extratos, terão especificação própria.

O painel preserva a lista quando houver espaço e ocupa a área inteira quando necessário ou a pedido do usuário. Aplicar o espaçamento por tarefa da UX-02. As medidas de referência podem ser refinadas após testes.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0401** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-268](../../adr/ADR-268.md) · [ADR-323](../../adr/ADR-323.md) · [ADR-345](../../adr/ADR-345.md) · [ADR-350](../../adr/ADR-350.md) · [FEATURE-03](../../features/FEATURE-03.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [06-operacoes](../../contracts/06-operacoes.md) · [20-solicitacoes](../../contracts/20-solicitacoes.md) · [02-densidade](../../ux/02-densidade.md) · [38-cadastros](../../ux/38-cadastros.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
