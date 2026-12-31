# SPEC-809 — Sugestões, avisos e privacidade

```yaml
{
  "id": "SPEC-809",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-309.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-310.md",
    "docs/adr/ADR-311.md",
    "docs/adr/ADR-312.md",
    "docs/adr/ADR-313.md",
    "docs/adr/ADR-314.md",
    "docs/adr/ADR-315.md",
    "docs/adr/ADR-316.md",
    "docs/adr/ADR-317.md",
    "docs/adr/ADR-318.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ux",
    "desktop"
  ],
  "tarefas": {
    "TASK-0809": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-309",
    "ADR-310",
    "ADR-311",
    "ADR-312",
    "ADR-313",
    "ADR-314",
    "ADR-315",
    "ADR-316",
    "ADR-317",
    "ADR-318"
  ],
  "requisitos": {
    "FR-001": "ADR-309 · Na V1.0, oferecer em Configurações → Notificações do desktop a preferência “Respostas do suporte”, desativada por padrão por usuário e dispositivo. Exigir ativação explícita e permissão do sistema operacional. Manter essa escolha independente dos alertas financeiros nativos e das atualizações de sugestões. Preservar o indicador interno mesmo com o canal nativo desativado.",
    "FR-002": "ADR-310 · Na V1.0, o autor acompanha em Minhas solicitações o protocolo, o histórico e a situação de cada sugestão enviada pela Central de Ajuda e Sugestões. O administrador geral conduz a triagem, atualiza a situação e pode enviar ao autor uma mensagem explicando a decisão.",
    "FR-003": "ADR-311 · Na V1.0, permitir exclusivamente ao administrador geral criar grupos por tema no portal administrativo, consultar as sugestões originais e vincular ou desvincular solicitações manualmente. Mostrar a quantidade de solicitações distintas vinculadas a cada tema para identificar as melhorias mais solicitadas. Esse total indica demanda e não determina a prioridade.",
    "FR-004": "ADR-312 · Na V1.0, somente o administrador geral pode solicitar no portal uma análise de semelhança entre uma sugestão e os temas existentes. A IA apresenta os temas recomendados e uma justificativa breve para cada um. O administrador geral pode confirmar individualmente um vínculo, escolher outro tema ou ignorar a recomendação.",
    "FR-005": "ADR-313 · Na V1.0, manter a edição individual e permitir exclusivamente ao administrador geral atualizar em lote a situação das sugestões de um mesmo tema no portal administrativo.",
    "FR-006": "ADR-314 · Na V1.0, manter o envio individual e permitir exclusivamente ao administrador geral enviar uma mensagem comum aos autores de sugestões selecionadas no portal administrativo. O envio exige confirmação própria e independe da atualização de situação.",
    "FR-007": "ADR-315 · Na V1.0, mostrar na Central de Ajuda e Sugestões do desktop o total de solicitações do autor com novidades ainda não visualizadas. Em “Minhas solicitações”, separar os indicadores de chamados de suporte e sugestões de melhoria e destacar os protocolos correspondentes.",
    "FR-008": "ADR-316 · Na V1.0, oferecer em Configurações → Notificações do desktop a preferência “Atualizações de sugestões”. Iniciar desativada para cada usuário e dispositivo. Exigir ativação explícita e permissão do sistema operacional. Manter a preferência independente dos alertas financeiros e das respostas do suporte.",
    "FR-009": "ADR-317 · Na V1.0, exibir no desktop o primeiro aviso nativo autorizado de uma resposta do suporte ou de uma novidade em sugestão. Durante um intervalo curto, reunir as novidades seguintes da mesma conta, categoria e protocolo nesse aviso, sem emitir outra notificação para cada evento. Definir a duração na especificação.",
    "FR-010": "ADR-318 · Na V1.0, deixar os horários de silêncio das notificações nativas a cargo do sistema operacional. O desktop não oferecerá uma agenda própria de silêncio para suporte e sugestões."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Notificações nativas opcionais de respostas do suporte.",
      "esperado": "Conferir o padrão desativado, a independência dos alertas financeiros e a preservação do indicador interno após recusa da permissão do sistema."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Acompanhamento de sugestões de melhoria pelo autor.",
      "esperado": "Conferir os seis estados no portal e na visão do autor. Verificar que “Planejada” não promete prazo e que “Implementada” indica disponibilidade."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Agrupamento manual de sugestões semelhantes.",
      "esperado": "Vincular duas sugestões ao mesmo tema, repetir uma vinculação e conferir o total de duas solicitações. Desvincular uma delas e conferir o total de uma."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Assistência da IA na triagem de sugestões.",
      "esperado": "Usar sugestões sintéticas com instruções indevidas e dados pessoais. Conferir a filtragem, a ausência de ações automáticas e a rejeição de temas inexistentes."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Atualização em lote da situação das sugestões.",
      "esperado": "Selecionar apenas parte de um grupo. Cancelar a revisão e verificar que nada mudou. Confirmar uma nova seleção e conferir os protocolos e históricos dos itens incluídos e excluídos."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Mensagens em lote com entrega privada por sugestão.",
      "esperado": "Cancelar na prévia e verificar a ausência de mensagens. Confirmar apenas parte de um grupo e conferir que os demais protocolos ficaram intactos."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Indicadores de novidades nas sugestões.",
      "esperado": "Simular dois chamados e três sugestões com novidades. Conferir o total de cinco mesmo que uma sugestão tenha mudado de situação e recebido duas mensagens."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Notificações nativas opcionais sobre sugestões de melhoria.",
      "esperado": "Ativar apenas as notificações de sugestões em um dispositivo. Conferir a independência dos outros canais e dispositivos. Revogar a permissão do sistema e verificar que os indicadores internos continuam disponíveis."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Agrupamento de notificações nativas por solicitação.",
      "esperado": "Registrar uma mudança de situação e duas mensagens na mesma sugestão dentro do intervalo. Conferir um aviso, três entradas no histórico e um protocolo destacado até a visualização de todas as novidades."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Verificar Horários de silêncio a cargo do sistema operacional.",
      "esperado": "Conferir que as três preferências por categoria continuam independentes e que o aplicativo não apresenta campos para programar horários de silêncio."
    }
  },
  "arquiteturas": [
    "ARQ-11.74",
    "ARQ-11.75",
    "ARQ-11.76",
    "ARQ-11.77",
    "ARQ-11.78",
    "ARQ-11.79",
    "ARQ-11.80",
    "ARQ-11.81",
    "ARQ-11.82",
    "ARQ-11.83"
  ]
}
```

## Objetivo e limites

Verificar as decisões de sugestões, avisos e privacidade. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-309 · Comparar janela minimizada, execução em segundo plano e aplicativo encerrado. Conferir o texto genérico e a interrupção dos envios ao expirar a sessão.
- ADR-309 · Acionar um aviso antigo após trocar de conta. Confirmar que o chamado continua privado e a resposta permanece não lida. Com a conta autora, verificar a abertura direta e a leitura após a visualização.
- ADR-310 · Registrar uma nota interna e enviar uma mensagem ao autor. Conferir que somente a mensagem aparece na resposta da API e no histórico do autor.
- ADR-310 · Tentar consultar a sugestão com outra conta do mesmo workspace e acessar notas internas com o papel de suporte. Confirmar a recusa em ambos os casos.
- ADR-311 · Agrupar sugestões com situações diferentes e verificar a preservação de cada protocolo, situação, mensagem e histórico após agrupar e desagrupar.
- ADR-311 · Conferir que o autor, o suporte e o administrador comum não conseguem consultar os grupos ou totais nem alterar vínculos, inclusive pela API.
- ADR-312 · Ignorar uma recomendação e conferir que os vínculos permanecem intactos. Revogar a permissão antes de confirmar e verificar que o servidor recusa a alteração.
- ADR-312 · Simular orçamento insuficiente e indisponibilidade do modelo. Confirmar que o administrador geral continua podendo agrupar manualmente.
- ADR-313 · Alterar uma sugestão em outra sessão após a revisão. Verificar que o servidor preserva a versão mais recente e informa o conflito pelo protocolo.
- ADR-313 · Revogar o papel antes da confirmação e verificar a recusa. Simular perda da resposta de uma operação autorizada e repetir a tentativa sem duplicar registros.
- ADR-314 · Selecionar dois protocolos de um autor e um de outro. Conferir uma mensagem por histórico e a ausência de dados de terceiros ou notas internas na resposta ao autor.
- ADR-314 · Simular falha parcial e perda de confirmação após gravar uma entrega. Reprocessar as pendências e conferir que a entrega concluída não se repete.
- ADR-314 · Revogar o papel de administrador geral antes de uma nova tentativa e verificar que o servidor recusa o envio.
- ADR-315 · Visualizar apenas a mudança de situação. Conferir que a sugestão continua destacada até a leitura das mensagens e que o indicador de suporte permanece intacto.
- ADR-315 · Registrar uma nota interna e alterar o grupo de uma sugestão sem novidades. Conferir que a contagem permanece igual e que outra conta não acessa os indicadores do autor.
- ADR-316 · Comparar mudanças de situação e mensagens com notas internas e alterações de grupo. Verificar o texto genérico com o aplicativo minimizado e a ausência de novos avisos após o encerramento.
- ADR-316 · Acionar um aviso após trocar de conta. Confirmar que a sugestão permanece privada. Com a conta autora, conferir a abertura direta e o registro apenas das novidades visualizadas.
- ADR-317 · Receber respostas em dois chamados diferentes e uma atualização de sugestão no mesmo intervalo. Conferir avisos separados e verificar que um alerta financeiro simultâneo mantém seu comportamento.
- ADR-317 · Conferir que uma nova resposta após o intervalo pode gerar outro aviso e que a troca de conta não compartilha o agrupamento anterior.
- ADR-318 · Com o silêncio do sistema ativo, receber uma resposta de suporte e uma atualização de sugestão. Conferir histórico, indicadores e leitura somente após visualização.
- ADR-318 · Desativar o silêncio no sistema e verificar que as preferências originais de cada categoria foram preservadas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0809** — Revisar apps/desktop, apps/admin e packages/ui. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.

Fontes · [ADR-309](../../adr/ADR-309.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-310](../../adr/ADR-310.md) · [ADR-311](../../adr/ADR-311.md) · [ADR-312](../../adr/ADR-312.md) · [ADR-313](../../adr/ADR-313.md) · [ADR-314](../../adr/ADR-314.md) · [ADR-315](../../adr/ADR-315.md) · [ADR-316](../../adr/ADR-316.md) · [ADR-317](../../adr/ADR-317.md) · [ADR-318](../../adr/ADR-318.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
