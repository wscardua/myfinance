# SPEC-402 — UX-02 · Densidade visual de listas e formulários

```yaml
{
  "id": "SPEC-402",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/02-densidade.md",
    "docs/adr/ADR-237.md",
    "docs/adr/ADR-238.md",
    "docs/adr/ADR-240.md",
    "docs/adr/ADR-265.md",
    "docs/adr/ADR-339.md",
    "docs/adr/ADR-351.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/20-solicitacoes.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0402": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-02"
  ],
  "requisitos": {
    "FR-001": "Aproximar linhas simples de consulta e dar mais espaço a campos, erros e ações.",
    "FR-002": "Verificar o limite da decisão UX-02."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Densidade visual de listas e formulários no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Usar a mesma regra nos dois clientes. A lista de chamados também pode ser compacta. O formulário de despesa também recebe mais espaço. Os temas da figura são exemplos independentes da densidade. Ambos os clientes preservam Claro, Escuro e Sistema."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Ampliar lista densa.",
      "esperado": "Ações continuam alcançáveis por teclado."
    }
  }
}
```

## Objetivo e limites

Verificar Densidade visual de listas e formulários conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Usar a mesma regra nos dois clientes. A lista de chamados também pode ser compacta. O formulário de despesa também recebe mais espaço. Os temas da figura são exemplos independentes da densidade. Ambos os clientes preservam Claro, Escuro e Sistema.

Tratar alturas como mínimas. Manter alvos acessíveis, quebra de texto, espaço para erros e foco visível. Expandir linhas com conteúdo longo ou ações adicionais. Preservar ordem e zoom mesmo quando o painel ocupar toda a área. Os números orientam o desenho inicial e podem ser ajustados após os testes.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0402** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [02-densidade](../../ux/02-densidade.md) · [ADR-237](../../adr/ADR-237.md) · [ADR-238](../../adr/ADR-238.md) · [ADR-240](../../adr/ADR-240.md) · [ADR-265](../../adr/ADR-265.md) · [ADR-339](../../adr/ADR-339.md) · [ADR-351](../../adr/ADR-351.md) · [06-operacoes](../../contracts/06-operacoes.md) · [20-solicitacoes](../../contracts/20-solicitacoes.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
