# SPEC-771 — Privacidade de documentos, propostas e janelas

```yaml
{
  "id": "SPEC-771",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-271.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-272.md",
    "docs/adr/ADR-273.md",
    "docs/adr/ADR-274.md",
    "docs/adr/ADR-275.md",
    "docs/adr/ADR-276.md",
    "docs/adr/ADR-277.md",
    "docs/adr/ADR-278.md",
    "docs/adr/ADR-279.md",
    "docs/adr/ADR-280.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0771": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-271",
    "ADR-272",
    "ADR-273",
    "ADR-274",
    "ADR-275",
    "ADR-276",
    "ADR-277",
    "ADR-278",
    "ADR-279",
    "ADR-280"
  ],
  "requisitos": {
    "FR-001": "ADR-271 · Com a privacidade ativa no desktop, solicitar confirmação a cada abertura de um documento original, inclusive ao reabrir o mesmo arquivo. Revelar o nome de um anexo não confirma sua abertura.",
    "FR-002": "ADR-272 · Com a privacidade ativa no desktop, integrar o aviso de exposição de dados à confirmação da exportação, sem abrir uma segunda janela. Manter as consultas protegidas durante e após o pedido.",
    "FR-003": "ADR-273 · Com a privacidade ativa, exibir na Central de Exportações, junto ao botão “Baixar ZIP”, o lembrete abaixo.",
    "FR-004": "ADR-274 · Com a privacidade ativa no desktop, ocultar inicialmente as perguntas e respostas do assistente financeiro, os títulos sensíveis e as prévias do histórico. Aplicar a ocultação também a dicas, rótulos e anúncios para leitores de tela.",
    "FR-005": "ADR-275 · Com a privacidade ativa no desktop, informar que o assistente financeiro preparou uma proposta. Oferecer “Cancelar” sem revelar detalhes ou “Revisar proposta” para abrir apenas a prévia versionada selecionada. Preservar a proteção das demais mensagens e telas. Ao sair da revisão, encerrar a exibição local.",
    "FR-006": "ADR-276 · Com o modo de privacidade ativo, apresentar os alertas financeiros dentro do aplicativo como avisos genéricos. Informar a prioridade em texto, inclusive para leitores de tela. Ocultar o assunto, nomes, contas, valores e demais detalhes também nas prévias e descrições acessíveis.",
    "FR-007": "ADR-277 · Na V1.0, oferecer notificações nativas de alertas financeiros no desktop para Windows, macOS e Linux. Iniciar com o canal desativado para cada combinação de usuário e dispositivo. Exigir ativação pelo usuário e respeitar a permissão do sistema operacional, os canais e a frequência configurados.",
    "FR-008": "ADR-278 · Por padrão, fechar a janela principal encerra o aplicativo desktop. Oferecer a preferência local “Continuar executando em segundo plano ao fechar a janela”, inicialmente desativada, somente quando a bandeja do sistema ou a barra de menus permitir reabrir e encerrar o aplicativo de forma acessível.",
    "FR-009": "ADR-279 · Quando o usuário fechar a janela e mantiver o desktop em segundo plano, ativar o modo de privacidade ao reabrir a janela pela bandeja do sistema ou pela barra de menus. Aplicar a mesma proteção da abertura do aplicativo, mesmo que a sessão e o workspace sejam os mesmos.",
    "FR-010": "ADR-280 · A cada restauração da janela minimizada do desktop, restabelecer o modo de privacidade antes de exibir a primeira tela ou anunciar valores por leitor de tela. Aplicar a regra mesmo após uma minimização breve, na mesma sessão e no mesmo workspace. Para visualizar os montantes autorizados no dashboard e nas demais consultas, o usuário deve acionar “Mostrar valores”."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Confirmação por abertura de documento original.",
      "esperado": "Cancelar o aviso e conferir que a tela e o leitor de tela não revelam conteúdo ou prévias."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Confirmação de exportação com privacidade ativa.",
      "esperado": "Revelar um detalhe, cancelar e verificar que as demais consultas continuam protegidas e que nenhum pedido foi criado."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Lembrete de privacidade junto ao download do ZIP.",
      "esperado": "Solicitar a exportação, ativar a privacidade e retornar à central mais tarde. Conferir o aviso visual e a leitura ao focar “Baixar ZIP” pelo teclado."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Exibição individual de mensagens do assistente financeiro.",
      "esperado": "Abrir o histórico com a privacidade ativa. Conferir que títulos sensíveis, prévias e mensagens permanecem ocultos na tela e para leitores de tela."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Revisão de proposta financeira com privacidade ativa.",
      "esperado": "Cancelar antes da revisão. Conferir que os detalhes permanecem ocultos e que não ocorre movimentação financeira."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Privacidade dos alertas financeiros dentro do desktop.",
      "esperado": "Gerar um alerta de risco de saldo insuficiente com a privacidade ativa. Conferir que a tela e o leitor de tela informam a prioridade sem revelar o assunto."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Notificações financeiras nativas opcionais no desktop.",
      "esperado": "Em Windows, macOS e Linux, conferir o padrão desativado, a ativação individual e o respeito à recusa ou retirada da permissão do sistema."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Execução opcional em segundo plano ao fechar a janela.",
      "esperado": "Conferir o padrão desativado e o encerramento ao fechar a janela sem controle acessível, inclusive se uma preferência anterior estiver ativa."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Privacidade ao reabrir a janela pela bandeja ou barra de menus.",
      "esperado": "Fechar a janela com valores visíveis e o aplicativo em segundo plano. Reabrir no mesmo workspace e conferir a ocultação desde a primeira exibição e o primeiro anúncio acessível."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Verificar Privacidade ao restaurar uma janela minimizada.",
      "esperado": "Minimizar com saldos visíveis e restaurar imediatamente. Conferir a ocultação desde a primeira exibição e o primeiro anúncio acessível."
    }
  },
  "arquiteturas": [
    "ARQ-11.36",
    "ARQ-11.37",
    "ARQ-11.38",
    "ARQ-11.39",
    "ARQ-11.40",
    "ARQ-11.41",
    "ARQ-11.42",
    "ARQ-11.43",
    "ARQ-11.44",
    "ARQ-11.45"
  ]
}
```

## Objetivo e limites

Verificar as decisões de privacidade de documentos, propostas e janelas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-271 · Confirmar a abertura, fechar e reabrir o mesmo arquivo. Conferir que o aviso reaparece e que as demais telas continuam protegidas.
- ADR-271 · Revogar a permissão entre o aviso e a confirmação. Verificar que o servidor impede a visualização.
- ADR-271 · Abrir um documento com acesso apenas para consulta e verificar que a permissão de exportação permanece inalterada.
- ADR-272 · Confirmar uma exportação com valores ocultos e comparar os valores autorizados em CSV e JSON com os registros de origem. Conferir que anexos não selecionados ficam de fora.
- ADR-272 · Revogar uma permissão antes da entrega e verificar o bloqueio do pacote e a ausência de dados revogados no resumo atualizado.
- ADR-273 · Iniciar dois downloads autorizados e conferir a revalidação em ambos, sem nova confirmação, alteração da privacidade ou mudança do vencimento.
- ADR-273 · Revogar o acesso ou deixar o prazo vencer após abrir a central. Conferir que o servidor bloqueia novos downloads.
- ADR-274 · Revelar pelo teclado uma resposta com uma fonte e uma proposta. Conferir que a pergunta permanece oculta, o documento continua fechado e nenhuma operação é confirmada.
- ADR-274 · Sair e retornar à conversa. Verificar a ocultação inicial e a aplicação das permissões atuais após revogação do acesso a uma fonte.
- ADR-275 · Abrir uma proposta por teclado e conferir a prévia completa com leitor de tela, mantendo as demais mensagens protegidas. Verificar que fechar a revisão oculta os detalhes e impede a confirmação pela tela anterior.
- ADR-275 · Alterar os efeitos antes de confirmar. Conferir que a versão anterior não é executada e que a nova exige outra confirmação. Repetir com acesso revogado e conferir o bloqueio sem revelar dados restritos.
- ADR-276 · Abrir um de dois alertas pelo teclado. Conferir que apenas o escolhido é revelado e que o fechamento restaura a ocultação.
- ADR-276 · Revogar o acesso ao recurso antes da abertura e verificar que os detalhes permanecem inacessíveis.
- ADR-276 · Conferir que alternar a privacidade mantém as configurações de frequência e canais e preserva o conteúdo previsto para avisos de segurança.
- ADR-277 · Alternar entre contas no mesmo dispositivo e usar a mesma conta em dois dispositivos. Conferir o isolamento das preferências.
- ADR-277 · Comparar a entrega com o aplicativo aberto, minimizado e encerrado. Verificar que o texto permanece genérico com a privacidade ativa ou desativada.
- ADR-277 · Acionar um aviso antigo após encerrar a sessão, trocar de conta ou revogar o acesso. Verificar que nenhum detalhe protegido aparece.
- ADR-278 · Habilitar a preferência, fechar a janela e testar “Abrir orgfin4u” e “Encerrar aplicativo” pelo teclado.
- ADR-278 · Verificar as quatro combinações das preferências de notificações e execução em segundo plano.
- ADR-278 · Expirar a sessão com a janela fechada e verificar que os fluxos cessam e que a reabertura exige nova autenticação.
- ADR-279 · Reabrir após a expiração da sessão e verificar que nenhuma consulta financeira ocorre antes da autenticação.
- ADR-279 · Comparar a reabertura pela bandeja com uma reconexão sem fechamento da janela. Conferir que apenas a reabertura restabelece a ocultação.
- ADR-280 · Alternar o foco sem minimizar, primeiro com valores visíveis e depois com valores ocultos. Conferir a preservação da escolha em ambos os casos.
- ADR-280 · Expirar a sessão durante a minimização e durante uma simples troca de foco. Conferir que a autenticação precede qualquer nova consulta.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0771** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-271](../../adr/ADR-271.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-272](../../adr/ADR-272.md) · [ADR-273](../../adr/ADR-273.md) · [ADR-274](../../adr/ADR-274.md) · [ADR-275](../../adr/ADR-275.md) · [ADR-276](../../adr/ADR-276.md) · [ADR-277](../../adr/ADR-277.md) · [ADR-278](../../adr/ADR-278.md) · [ADR-279](../../adr/ADR-279.md) · [ADR-280](../../adr/ADR-280.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
