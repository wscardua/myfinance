# SPEC-819 — Busca de protocolos e envio de respostas

```yaml
{
  "id": "SPEC-819",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-319.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-320.md",
    "docs/adr/ADR-321.md",
    "docs/adr/ADR-322.md",
    "docs/adr/ADR-323.md",
    "docs/adr/ADR-324.md",
    "docs/adr/ADR-325.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0819": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-319",
    "ADR-320",
    "ADR-321",
    "ADR-322",
    "ADR-323",
    "ADR-324",
    "ADR-325"
  ],
  "requisitos": {
    "FR-001": "ADR-319 · Na V1.0, ordenar os envios do autor em “Minhas solicitações” da Central de Ajuda e Sugestões pela última atualização visível ao autor, da mais recente para a mais antiga. No desktop, permitir combinar a pesquisa com os filtros e limpar os critérios para voltar à lista completa do autor.",
    "FR-002": "ADR-320 · Na V1.0, oferecer no desktop duas referências para o filtro de período de chamados e sugestões. Mostrar a referência selecionada junto às datas inicial e final.",
    "FR-003": "ADR-321 · Na V1.0, oferecer o botão “Carregar mais” em “Minhas solicitações” no desktop. A cada acionamento, acrescentar os próximos resultados aos já exibidos. Preservar os filtros, a ordenação pela última atualização visível, a posição de leitura e o foco de navegação. Definir a quantidade de registros por carregamento na especificação.",
    "FR-004": "ADR-322 · Na V1.0, quando chegar uma novidade durante a consulta de “Minhas solicitações” no desktop, atualizar imediatamente os indicadores da Central. Oferecer “Ver atualizações” acima da lista e anunciar a ação aos leitores de tela sem mover o foco, a posição de leitura ou os protocolos já exibidos, inclusive após carregar mais resultados.",
    "FR-005": "ADR-323 · Na V1.0, abrir os detalhes de chamados e sugestões da Central de Ajuda e Sugestões em um painel lateral no desktop. Manter a lista visível quando houver espaço. Permitir expandir o painel para a tela inteira e usar esse formato automaticamente em janelas estreitas.",
    "FR-006": "ADR-324 · Na V1.0, preservar no desktop o texto de cada resposta ainda não enviada pelo autor de um chamado. Manter rascunhos separados por usuário, sessão e protocolo, exclusivamente na memória da sessão. Não gravar o texto em disco, sincronizá-lo com o servidor ou enfileirar envios.",
    "FR-007": "ADR-325 · Na V1.0, se a conexão cair depois que o autor enviar uma resposta em um chamado da Central de Ajuda e Sugestões, exibir “Envio não confirmado” no desktop. Ao reconectar, consultar automaticamente o resultado da operação original. Manter a opção “Verificar envio”. Limitar as consultas automáticas e definir limites e intervalos na especificação."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Busca e filtros em Minhas solicitações.",
      "esperado": "Buscar por protocolo, título e assunto. Combinar tipo, situação, período e leitura. Conferir a ordem dos resultados e a restauração da lista ao limpar os critérios."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Data de referência do filtro de período em Minhas solicitações.",
      "esperado": "Filtrar dezembro para um chamado aberto em novembro cuja última resposta visível ocorreu em dezembro. Conferir que aparece por padrão e fica fora ao selecionar “Data de abertura”."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Carregamento progressivo em Minhas solicitações.",
      "esperado": "Usar apenas o teclado e um leitor de tela para carregar dois conjuntos e chegar ao fim da lista. Conferir o foco, a posição e os anúncios de quantidade."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Novidades durante a consulta de solicitações.",
      "esperado": "Receber uma resposta de suporte durante a leitura de uma lista ampliada. Conferir indicadores, anúncio acessível, foco e posição antes de acionar “Ver atualizações”."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Painel lateral expansível para detalhes de solicitações.",
      "esperado": "Abrir um chamado em uma lista ampliada e filtrada, expandir o painel e fechar pelo teclado. Conferir posição, filtros e retorno do foco."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Rascunhos temporários de respostas em chamados de suporte.",
      "esperado": "Escrever textos diferentes em dois chamados, fechar o painel e voltar a cada um. Confirmar a restauração isolada e a ausência de envio automático."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Confirmação de envio de respostas após falha de conexão.",
      "esperado": "Interromper a conexão após o servidor registrar a resposta. Verificar que a reconexão e uma consulta manual simultânea resultam em uma única mensagem no histórico."
    }
  },
  "arquiteturas": [
    "ARQ-11.84",
    "ARQ-11.85",
    "ARQ-11.86",
    "ARQ-11.87",
    "ARQ-11.88",
    "ARQ-11.89",
    "ARQ-11.90"
  ]
}
```

## Objetivo e limites

Verificar as decisões de busca de protocolos e envio de respostas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-319 · Pesquisar o protocolo de outro autor do mesmo workspace e confirmar que os resultados e totais não revelam sua existência.
- ADR-319 · Filtrar novidades e pesquisar por assunto. Conferir que a lista não expõe conteúdo privado nem altera os indicadores de leitura.
- ADR-320 · Acrescentar uma nota interna em janeiro e conferir que a data visível e os resultados de dezembro permanecem iguais. Repetir com uma mudança de grupo em uma sugestão.
- ADR-320 · Filtrar duas solicitações abertas no mesmo mês e atualizadas em ordem inversa à abertura. Conferir que a mais recentemente atualizada continua primeiro.
- ADR-321 · Interromper a consulta e tentar novamente. Conferir que nenhum protocolo se repete e que os filtros, a ordenação e os indicadores de leitura permanecem intactos.
- ADR-321 · Alterar os filtros com uma consulta em andamento e verificar que os resultados antigos são descartados. Tentar reutilizar o cursor de outra conta e confirmar que nenhum dado do outro autor é retornado.
- ADR-322 · Atualizar a lista com filtros ativos. Conferir a ordem dos protocolos e a preservação das mensagens não lidas, inclusive se chegar uma resposta tardia da paginação anterior.
- ADR-322 · Reconectar com novidades e acesso revogado a um item. Verificar a consulta automática, a remoção imediata do item e a atualização dos totais sem depender do botão.
- ADR-323 · Reduzir a largura da janela e verificar a exibição em tela inteira, a identificação do protocolo pelo leitor de tela e o estado de leitura das mensagens ainda não vistas.
- ADR-323 · Trocar rapidamente de protocolo e simular respostas fora de ordem. Conferir que dados do anterior não aparecem no atual. Revogar o acesso e verificar a remoção dos detalhes.
- ADR-324 · Descartar uma resposta ou confirmar seu envio. Verificar que o outro rascunho permanece intacto.
- ADR-324 · Simular queda de conexão, reconexão autorizada, revogação, expiração e novo login. Conferir que a retomada só ocorre na mesma sessão autorizada.
- ADR-324 · Comparar a execução em segundo plano com o encerramento efetivo. Verificar o aviso de perda e a ausência de rascunhos após reiniciar.
- ADR-325 · Simular recusa definitiva e conferir a restauração do texto sem transmissão automática. Repetir com resultado incerto e verificar que o envio permanece pendente.
- ADR-325 · Simular indisponibilidade prolongada, conferir o limite de consultas e usar a verificação manual após a recuperação.
- ADR-325 · Revogar o acesso ou trocar de conta antes da resposta da consulta. Conferir que o resultado e o texto permanecem inacessíveis.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0819** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-319](../../adr/ADR-319.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-320](../../adr/ADR-320.md) · [ADR-321](../../adr/ADR-321.md) · [ADR-322](../../adr/ADR-322.md) · [ADR-323](../../adr/ADR-323.md) · [ADR-324](../../adr/ADR-324.md) · [ADR-325](../../adr/ADR-325.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
