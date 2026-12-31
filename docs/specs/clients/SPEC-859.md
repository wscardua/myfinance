# SPEC-859 — Período e navegação do dashboard

```yaml
{
  "id": "SPEC-859",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-359.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-360.md",
    "docs/adr/ADR-361.md",
    "docs/adr/ADR-362.md",
    "docs/adr/ADR-363.md",
    "docs/adr/ADR-364.md",
    "docs/adr/ADR-365.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0859": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-359",
    "ADR-360",
    "ADR-361",
    "ADR-362",
    "ADR-363",
    "ADR-364",
    "ADR-365"
  ],
  "requisitos": {
    "FR-001": "ADR-359 · Na V1.0, ajustar à largura disponível a quantidade de pontos desenhados no gráfico de fluxo de caixa do dashboard. Identificar a visão resumida e permitir selecionar um intervalo pelo teclado, calendário ou arraste para ampliar o trecho e consultar os pontos originais.",
    "FR-002": "ADR-360 · Na V1.0, permitir ampliar um trecho do gráfico de fluxo de caixa no dashboard de duas formas.",
    "FR-003": "ADR-361 · Na V1.0, mostrar as datas inicial e final do trecho ampliado no gráfico de fluxo de caixa e oferecer duas ações distintas, acessíveis pelo teclado.",
    "FR-004": "ADR-362 · Na V1.0, quando o usuário aplicar ao dashboard o intervalo do gráfico, guardar em memória apenas as datas inicial e final do período imediatamente anterior. Exibir essas datas junto ao botão “Desfazer alteração de período” no dashboard financeiro. Uma nova aplicação substitui a referência anterior.",
    "FR-005": "ADR-363 · Na V1.0, oferecer três atalhos e um intervalo personalizado no filtro geral do dashboard financeiro. Mostrar as datas inicial e final, ambas inclusivas, antes de aplicar a seleção.",
    "FR-006": "ADR-364 · Na V1.0, ao abrir o dashboard financeiro pela primeira vez em uma nova sessão, usar “Mês atual” quando o usuário não tiver definido um padrão para aquele workspace. Permitir escolher explicitamente “Mês atual”, “Mês anterior” ou “Ano atual” como atalho inicial.",
    "FR-007": "ADR-365 · Na V1.0, guardar no servidor apenas o identificador do atalho inicial escolhido explicitamente pelo usuário para cada workspace. Após autenticar o usuário e validar o acesso ao espaço, recuperar a preferência automaticamente para a primeira consulta do dashboard na nova sessão, inclusive em outro computador ou após reinstalação."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Visão resumida de séries extensas no fluxo de caixa.",
      "esperado": "Usar uma série extensa com um déficit de um dia entre saldos positivos. Reduzir a largura e conferir o destaque, as transições e a correspondência com o mínimo original."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Seleção de intervalo por datas ou arraste no gráfico de fluxo de caixa.",
      "esperado": "Em uma visão anual, arrastar sobre uma queda breve e conferir a ampliação automática e as duas datas."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Aplicação explícita do intervalo ampliado ao dashboard.",
      "esperado": "Em um dashboard anual, ampliar março e abril. Conferir que os indicadores continuam anuais. Usar “Ver período completo” e verificar o retorno à visão anual."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Desfazer a última alteração de período pelo gráfico.",
      "esperado": "Partir do ano inteiro, aplicar março e abril e depois aplicar apenas abril. Desfazer uma vez e conferir o retorno a março e abril, sem uma segunda etapa para voltar ao ano inteiro."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Atalhos de período no dashboard financeiro.",
      "esperado": "Em janeiro, conferir que “Mês anterior” cobre dezembro do ano anterior. Em março de um ano bissexto, conferir o término em 29 de fevereiro."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Período inicial do dashboard por usuário e workspace.",
      "esperado": "Abrir um workspace sem preferência e conferir o mês atual. Configurar “Ano atual”, consultar um intervalo personalizado e iniciar nova sessão. Conferir o ano completo com os valores ocultos."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Sincronização do período inicial do dashboard entre dispositivos.",
      "esperado": "Escolher “Ano atual” em um computador e abrir uma nova sessão da mesma conta e workspace em outro. Conferir o período recuperado e a ocultação dos valores."
    }
  },
  "arquiteturas": [
    "ARQ-11.124",
    "ARQ-11.125",
    "ARQ-11.126",
    "ARQ-11.127",
    "ARQ-11.128",
    "ARQ-11.129",
    "ARQ-11.130"
  ]
}
```

## Objetivo e limites

Verificar as decisões de período e navegação do dashboard. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-359 · Comparar cenários com extremos em datas distintas e conferir o marcador entre realizado e projetado. Verificar que a ausência de projeção não gera pontos de saldo zero.
- ADR-359 · Ampliar um intervalo pelo teclado e comparar os pontos originais com a tabela. Conferir que o resumo de déficits do período permanece inalterado.
- ADR-360 · Ajustar o intervalo pelo teclado e comparar o trecho com a seleção equivalente pelo calendário. Confirmar que os dados da tabela e os indicadores anuais permanecem disponíveis.
- ADR-360 · Acionar “Ver período completo” pelo teclado. Conferir as datas originais, os filtros e os cenários antes e depois da ampliação.
- ADR-361 · Repetir a seleção e acionar “Aplicar período ao dashboard” pelo teclado. Conferir março e abril nos dados dependentes do período, mantendo os demais filtros e cenários autorizados.
- ADR-361 · Simular uma resposta anual atrasada após aplicar o intervalo. Verificar que os dados anuais não substituem os resultados do novo período.
- ADR-362 · Alterar um cenário autorizado antes de desfazer. Conferir que o cenário permanece selecionado e que os resultados vêm de nova consulta para as datas restauradas.
- ADR-362 · Verificar separadamente a limpeza ao editar o período geral, sair da tela, trocar de workspace e encerrar a sessão. Conferir que ampliar o gráfico sem aplicar as datas preserva a referência.
- ADR-363 · Simular uma virada de mês em que o dispositivo e o workspace estejam em dias diferentes. Conferir a prévia pelo calendário do workspace e a preservação das datas de efeito.
- ADR-363 · Após aplicar um intervalo pelo gráfico, visualizar um atalho e cancelar. Conferir que a opção de desfazer permanece disponível. Aplicar o atalho e verificar o descarte da referência.
- ADR-364 · Configurar “Mês anterior” e abrir uma nova sessão em janeiro. Verificar que o intervalo corresponde a dezembro do ano anterior no fuso do workspace.
- ADR-364 · Conferir a independência das escolhas de dois membros no mesmo workspace e do mesmo usuário em dois workspaces.
- ADR-365 · Manter uma consulta personalizada aberta no primeiro dispositivo e alterar o padrão no segundo. Conferir que a consulta em andamento permanece intacta e que a próxima sessão adota o novo padrão.
- ADR-365 · Tentar ler ou alterar a preferência de outro membro e repetir após revogação de acesso ao espaço. Conferir a recusa e o descarte de respostas tardias após trocar de conta.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0859** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-359](../../adr/ADR-359.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-360](../../adr/ADR-360.md) · [ADR-361](../../adr/ADR-361.md) · [ADR-362](../../adr/ADR-362.md) · [ADR-363](../../adr/ADR-363.md) · [ADR-364](../../adr/ADR-364.md) · [ADR-365](../../adr/ADR-365.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
