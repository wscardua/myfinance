# SPEC-741 — Fluxo realizado e projetado

```yaml
{
  "id": "SPEC-741",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-241.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-242.md",
    "docs/adr/ADR-243.md",
    "docs/adr/ADR-244.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0741": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-241",
    "ADR-242",
    "ADR-243",
    "ADR-244"
  ],
  "requisitos": {
    "FR-001": "ADR-241 · No dashboard financeiro, mostrar a evolução do saldo do fluxo de caixa em um gráfico com Recharts, inicialmente com duas séries na mesma moeda de apresentação e na mesma escala. Usar linha contínua para o realizado, linha tracejada para o projetado e marcador vertical no instante de referência.",
    "FR-002": "ADR-242 · No dashboard financeiro, abrir o gráfico integrado com o realizado e o cenário provável. Permitir acrescentar e retirar o otimista e o pessimista de forma independente. A comparação dos três cenários do fluxo de caixa mantém uma única linha contínua para o histórico e o marcador do instante de referência.",
    "FR-003": "ADR-243 · No dashboard financeiro, destacar os trechos projetados abaixo de zero no gráfico e identificar os saldos negativos na tabela acessível. Para cada cenário visível com déficit no período selecionado, exibir um resumo compacto com o nome do cenário, a primeira data com saldo negativo e o menor saldo projetado, com moeda e data. Usar sinais e rótulos nos dois temas.",
    "FR-004": "ADR-244 · No dashboard, permitir abrir um painel lateral de consulta pelo resumo de déficits, por um ponto projetado do gráfico ou pela célula correspondente da tabela acessível. Identificar data, cenário e moeda. Exibir o saldo de partida, as entradas e saídas previstas até a data selecionada e o saldo projetado. Distinguir compromissos confirmados de estimativas."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Gráfico integrado de fluxo de caixa realizado e projetado.",
      "esperado": "Comparar legenda, pontos e tabela com as séries fornecidas pelos domínios, inclusive na data de referência e nos dois temas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Comparação opcional de cenários no fluxo de caixa.",
      "esperado": "Abrir o gráfico, ativar cada cenário adicional isoladamente e depois ambos. Conferir que o histórico aparece uma única vez e permanece inalterado."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Destaque e resumo de déficits projetados por cenário.",
      "esperado": "Com saldo provável positivo e pessimista negativo a partir de 15/08, atingindo o mínimo de −R$ 2.350,00 em 22/08, verificar as duas datas e o valor somente no resumo pessimista."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Painel lateral de composição do saldo projetado.",
      "esperado": "Abrir a mesma projeção pelos três pontos de acesso e comparar data, cenário, moeda e saldo. Conferir os filtros ao fechar o painel e ao abrir a tela completa."
    }
  },
  "arquiteturas": [
    "ARQ-11.06",
    "ARQ-11.07",
    "ARQ-11.08",
    "ARQ-11.09"
  ]
}
```

## Objetivo e limites

Verificar as decisões de fluxo realizado e projetado. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-241 · Para um compromisso de R$ 500 com R$ 200 pagos, verificar que a saída realizada reflete R$ 200 e que só os R$ 300 restantes afetam a previsão.
- ADR-241 · Simular indisponibilidade da projeção e conferir a preservação do histórico e do aviso na visualização e na tabela.
- ADR-242 · Comparar dois saldos iguais e um negativo na mesma data. Conferir rótulos, valores e moeda no gráfico e nas colunas da tabela.
- ADR-242 · Retirar as duas projeções adicionais e conferir o retorno à visualização inicial.
- ADR-243 · Restringir o período a partir de 20/08 e verificar que a primeira data negativa corresponde ao intervalo exibido. Ocultar o cenário pessimista e verificar a retirada do resumo sem alterar notificações.
- ADR-243 · Conferir separadamente um cenário com mínimo zero e outro indisponível. Nenhum deve gerar resumo de déficit.
- ADR-244 · Com uma estimativa de R$ 500 coberta por um compromisso de R$ 300, verificar que a parcela estimada restante é de R$ 200. Conferir que a saída prevista total continua em R$ 500.
- ADR-244 · Revogar o acesso a uma conta antes da consulta e conferir que seus dados e totais derivados não aparecem no painel.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0741** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-241](../../adr/ADR-241.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-242](../../adr/ADR-242.md) · [ADR-243](../../adr/ADR-243.md) · [ADR-244](../../adr/ADR-244.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
