# SPEC-850 — Acessibilidade e zoom

```yaml
{
  "id": "SPEC-850",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-350.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-351.md",
    "docs/adr/ADR-352.md",
    "docs/adr/ADR-353.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0850": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-350",
    "ADR-351",
    "ADR-352",
    "ADR-353"
  ],
  "requisitos": {
    "FR-001": "ADR-350 · Na V1.0, validar os componentes compartilhados, os controles específicos de cada cliente e um fluxo completo inicial em cada aplicativo. Percorrer cada tarefa usando somente o teclado e repetir com leitor de tela. Verificar se o foco segue uma ordem lógica e permanece visível, se os controles têm nomes claros e se os erros são anunciados e associados aos campos correspondentes. Ao fechar um diálogo, conferir o retorno do foco ao controle que o abriu ou ao próximo passo lógico se o controle tiver desaparecido.",
    "FR-002": "ADR-351 · Na V1.0, adaptar as telas do desktop e do portal administrativo à largura disponível ao alterar o zoom ou redimensionar a janela. Quando faltar espaço, empilhar campos e ações em ordem lógica de leitura e navegação. Manter os dados digitados, o foco visível no controle ativo e o acesso aos botões e às mensagens de erro associadas aos campos.",
    "FR-003": "ADR-352 · Na V1.0, oferecer “Ampliar”, “Reduzir” e “Restaurar zoom” no menu “Exibir” do aplicativo desktop. Mostrar o atalho de cada ação e o percentual de zoom atual. Manter o percentual sincronizado com o nível aplicado, inclusive após usar o teclado. “Restaurar zoom” retorna ao nível padrão e apaga a preferência local da conta ativa nesse dispositivo.",
    "FR-004": "ADR-353 · Na V1.0, guardar localmente o último percentual de zoom do desktop escolhido pelo usuário autenticado. Após autenticar a mesma conta no mesmo dispositivo, aplicar o percentual salvo e atualizar a indicação no menu “Exibir”. Usar o nível padrão quando não houver preferência para essa conta no dispositivo."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Validação de acessibilidade por componente e fluxo essencial.",
      "esperado": "Repetir os dois fluxos ao ampliar a interface e redimensionar a janela. Conferir a preservação dos dados e do foco e o acesso às ações e aos erros."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Reorganização da interface ao ampliar ou redimensionar a janela.",
      "esperado": "Repetir os fluxos essenciais com teclado e leitor de tela ao ampliar a interface, estreitar a janela e voltar ao tamanho inicial."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Controles de zoom pelo menu Exibir e pelo teclado.",
      "esperado": "Alternar menu e teclado para ampliar, reduzir e restaurar o zoom. Conferir o percentual após cada ação em Windows, macOS e Linux."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Preferência local de zoom por usuário e dispositivo.",
      "esperado": "Ajustar o zoom, trocar de workspace e reabrir o aplicativo. Conferir que o percentual permanece após a autenticação e corresponde ao menu."
    }
  },
  "arquiteturas": [
    "ARQ-11.115",
    "ARQ-11.116",
    "ARQ-11.117",
    "ARQ-11.118"
  ]
}
```

## Objetivo e limites

Verificar as decisões de acessibilidade e zoom. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-350 · Executar os dois percursos com dados fictícios, sem mouse. Verificar a ordem do foco ao avançar e voltar entre controles.
- ADR-350 · Com o leitor de tela, conferir rótulos, erros e o resultado da operação. Verificar que o conteúdo oculto permanece privado.
- ADR-350 · Cancelar um diálogo e conferir a posição do foco antes de retomar a tarefa.
- ADR-351 · No lançamento manual, mudar a largura com um campo inválido em foco. Conferir os dados preenchidos, a mensagem de erro e o acesso à confirmação após a correção.
- ADR-351 · No portal administrativo, ampliar a tela durante a redação de uma resposta. Conferir que o texto e o foco permanecem no campo de resposta e que o botão de envio continua acessível.
- ADR-351 · Em uma tabela larga, percorrer as colunas e verificar que a rolagem horizontal fica dentro da tabela.
- ADR-352 · Durante o lançamento manual, conferir o acesso ao menu por teclado e leitor de tela. Ao fechar o menu, verificar o retorno do foco e a preservação dos campos preenchidos.
- ADR-353 · Entrar com outra conta sem ajuste salvo e conferir o padrão. Escolher outro nível e voltar à primeira conta. Conferir a independência das preferências.
- ADR-353 · Usar a mesma conta em dois dispositivos com níveis distintos. Restaurar o zoom em um deles, entrar novamente e verificar que o outro dispositivo e as demais contas mantêm seus ajustes.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0850** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-350](../../adr/ADR-350.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-351](../../adr/ADR-351.md) · [ADR-352](../../adr/ADR-352.md) · [ADR-353](../../adr/ADR-353.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
