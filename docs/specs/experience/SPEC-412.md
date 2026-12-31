# SPEC-412 — UX-12 · Replanejamento do orçamento por categoria

```yaml
{
  "id": "SPEC-412",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/ux/12-orcamento.md",
    "docs/features/FEATURE-12.md",
    "docs/data-model/12-planejamento.md",
    "docs/ux/44-orcamentos-recorrentes.md",
    "docs/ux/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "security"
  ],
  "tarefas": {
    "TASK-0412": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "UX-12"
  ],
  "requisitos": {
    "FR-001": "Escolher a origem e o destino, informar um valor e revisar os dois limites calculados pelo servidor.",
    "FR-002": "Verificar o limite da decisão UX-12."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Replanejamento do orçamento por categoria no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "No exemplo, Alimentação gastou R$ 680 de R$ 600. Lazer gastou R$ 150 de R$ 300. Ao remanejar R$ 80, os limites passam a R$ 680 e R$ 220. Sobram R$ 70 de margem em Lazer. O ajuste é opcional e o excesso original permanece no histórico."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Remanejar acima do limite disponível.",
      "esperado": "Não aplicar alteração parcial."
    }
  }
}
```

## Objetivo e limites

Verificar Replanejamento do orçamento por categoria conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

No exemplo, Alimentação gastou R$ 680 de R$ 600. Lazer gastou R$ 150 de R$ 300. Ao remanejar R$ 80, os limites passam a R$ 680 e R$ 220. Sobram R$ 70 de margem em Lazer. O ajuste é opcional e o excesso original permanece no histórico.

Limitar o ajuste ao período escolhido. Preservar o limite base recorrente e discriminar a margem acumulada, o ajuste do período e a despesa por competência. Se houver acúmulo ativo, mostrar o impacto no valor a transportar. Não reclassificar gastos nem movimentar dinheiro.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0412** — Conferir o cliente indicado na fonte e os componentes compartilhados de packages/ui. Registrar foco, nome acessível e mensagem após cada transição.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [12-orcamento](../../ux/12-orcamento.md) · [FEATURE-12](../../features/FEATURE-12.md) · [12-planejamento](../../data-model/12-planejamento.md) · [44-orcamentos-recorrentes](../../ux/44-orcamentos-recorrentes.md) · [REVIEW](../../ux/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
