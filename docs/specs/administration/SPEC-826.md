# SPEC-826 — Situações, vínculos e prioridade

```yaml
{
  "id": "SPEC-826",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-326.md",
    "docs/architecture/ARQ-11-clients.md",
    "docs/adr/ADR-327.md",
    "docs/adr/ADR-328.md",
    "docs/adr/ADR-329.md",
    "docs/adr/ADR-330.md",
    "docs/adr/ADR-331.md",
    "docs/adr/ADR-332.md",
    "docs/adr/ADR-333.md",
    "docs/adr/ADR-334.md",
    "docs/adr/ADR-335.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "ux"
  ],
  "tarefas": {
    "TASK-0826": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-326",
    "ADR-327",
    "ADR-328",
    "ADR-329",
    "ADR-330",
    "ADR-331",
    "ADR-332",
    "ADR-333",
    "ADR-334",
    "ADR-335"
  ],
  "requisitos": {
    "FR-001": "ADR-326 · Na V1.0, apresentar as mesmas situações de atendimento ao autor no desktop e ao administrador geral no portal administrativo. Usar a situação registrada pelo servidor nos filtros, nos detalhes e na fila de atendimento.",
    "FR-002": "ADR-327 · Na V1.0, quando o administrador geral apresentar uma solução e o chamado passar a Resolvido, perguntar ao autor no desktop se o problema foi resolvido. Informar o prazo de encerramento automático. Aplicar essa regra exclusivamente aos chamados resolvidos.",
    "FR-003": "ADR-328 · Na V1.0, contar sete dias corridos a partir da entrada do chamado em Resolvido. Ao apresentar a solução, informar ao autor a data e a hora previstas para o encerramento automático. Se ainda não houver resposta, enviar um lembrete 48 horas antes do vencimento.",
    "FR-004": "ADR-329 · Na V1.0, permitir ao autor reabrir o mesmo protocolo quando o problema voltar durante os sete dias corridos posteriores ao último encerramento efetivo, por confirmação ou automático. Contar a partir da entrada em “Encerrado”, independentemente do prazo anterior para testar a solução.",
    "FR-005": "ADR-330 · Na V1.0, quando o autor abrir um novo chamado vinculado, permitir consultar o anterior a partir do novo e retornar ao novo pelo anterior. Oferecer os links nos detalhes da solicitação no desktop e no portal de suporte.",
    "FR-006": "ADR-331 · Na V1.0, ao solicitar suporte no desktop, o autor pode escolher uma categoria em linguagem simples ou enviar o chamado sem preencher o campo. Oferecer “Outro” quando a lista não cobrir o problema e “Não sei identificar” quando o autor tiver dúvida.",
    "FR-007": "ADR-332 · Na V1.0, ao solicitar suporte no desktop, oferecer uma pergunta opcional, independente da categoria do chamado.",
    "FR-008": "ADR-333 · Na V1.0, o administrador geral classifica os chamados na fila de suporte em quatro níveis de prioridade. Avaliar o impacto real, a quantidade de usuários afetados, a disponibilidade de uma alternativa, a gravidade e a urgência da ocorrência.",
    "FR-009": "ADR-334 · Na V1.0, quando o administrador geral confirmar a prioridade Crítica e o servidor registrar a classificação, destacar imediatamente o chamado na fila e emitir um alerta interno no portal administrativo. A indicação de impacto pelo autor não dispara o escalonamento.",
    "FR-010": "ADR-335 · Na V1.0, mostrar ao administrador geral no portal administrativo o tempo decorrido desde a abertura dos chamados que aguardam a primeira resposta e a prioridade definida pelo administrador geral. Restringir a consulta à fila autorizada, conforme a REV-04."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Seis situações dos chamados de suporte.",
      "esperado": "Conferir os seis rótulos nos dois clientes, nos filtros e no histórico de um protocolo autorizado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Encerramento de chamados resolvidos por confirmação ou prazo.",
      "esperado": "Conferir as duas respostas do autor e os respectivos resultados no desktop e no portal."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Prazo e lembrete para encerramento de chamados resolvidos.",
      "esperado": "Simular entrada em “Resolvido” em 1º de março às 10h, sem mudança de fuso. Conferir o lembrete em 6 de março às 10h e o encerramento em 8 de março às 10h se não houver resposta."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Reabertura de chamados encerrados.",
      "esperado": "Reabrir no segundo dia após confirmação do autor e no quinto dia após encerramento automático. Conferir o protocolo, os motivos registrados e o retorno à fila."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Navegação bidirecional entre chamados vinculados.",
      "esperado": "Com acesso aos dois chamados, navegar nos dois sentidos pelo desktop e pelo portal. Conferir históricos independentes e preservação do encerramento anterior."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Categoria opcional na abertura de chamados de suporte.",
      "esperado": "Abrir chamados sem preencher o campo, com “Outro”, com “Não sei identificar” e com uma categoria específica. Confirmar a criação de cada protocolo."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Impacto informado pelo autor na triagem de chamados.",
      "esperado": "Abrir um chamado sem resposta e outro com “Não sei identificar”. Conferir a distinção na fila."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Quatro níveis de prioridade dos chamados de suporte.",
      "esperado": "Comparar uma dúvida, uma dificuldade com alternativa, um bloqueio individual e uma falha generalizada. Conferir a disponibilidade dos quatro níveis na fila."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Escalonamento automático de chamados críticos.",
      "esperado": "Informar impacto máximo na abertura, classificar como Alta e depois confirmar Crítica. Conferir que apenas a última ação gera destaque e alerta."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Verificar Tempo de espera e prioridade sem metas de primeira resposta.",
      "esperado": "Conferir o tempo desde a abertura e a prioridade em chamados com tempos de espera distintos. Verificar a ausência de indicadores de cumprimento de metas."
    }
  },
  "arquiteturas": [
    "ARQ-11.91",
    "ARQ-11.92",
    "ARQ-11.93",
    "ARQ-11.94",
    "ARQ-11.95",
    "ARQ-11.96",
    "ARQ-11.97",
    "ARQ-11.98",
    "ARQ-11.99",
    "ARQ-11.100"
  ]
}
```

## Objetivo e limites

Verificar as decisões de situações, vínculos e prioridade. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-326 · Simular uma solicitação de informações do administrador geral e a resposta do autor com perda da confirmação. Consultar o resultado original e verificar que a mudança de situação aparece uma única vez.
- ADR-326 · Confirmar que apresentar uma solução não encerra o atendimento por si só e que as situações dos chamados permanecem separadas das sugestões.
- ADR-327 · Simular vencimento sem aviso prévio e em “Aguardando usuário”. Confirmar que nenhum dos casos gera encerramento automático.
- ADR-327 · Registrar uma resposta antes da conclusão da rotina e simular perda de conexão do autor. Verificar que a resposta impede o encerramento por prazo.
- ADR-327 · Repetir uma execução após encerramento e após nova resolução do mesmo protocolo. Conferir a preservação do histórico e da resolução vigente.
- ADR-328 · Atrasar o envio até 7 de março às 15h. Conferir que o prazo passou para 9 de março às 15h. Simular falha de envio e verificar que o chamado não é encerrado automaticamente.
- ADR-328 · Registrar a continuidade do problema antes do vencimento. Apresentar nova solução e verificar que o prazo e o lembrete anteriores não interferem na nova contagem.
- ADR-329 · Simular atraso do lembrete que adie o encerramento automático. Conferir que o prazo de reabertura começa no encerramento efetivo.
- ADR-329 · No décimo dia, oferecer um novo protocolo vinculado sem alterar o anterior. Para outro problema, orientar a abertura separada.
- ADR-329 · Repetir uma confirmação e tentar reabrir com outra conta. Verificar que não há duplicidade nem acesso indevido.
- ADR-330 · Com acesso a apenas um chamado, verificar que a interface e a resposta da API omitem o protocolo relacionado. Repetir com outro usuário do mesmo workspace.
- ADR-330 · Revogar o acesso ao destino entre a exibição e o acionamento do link. Conferir a recusa sem exposição de mensagens ou metadados do destino.
- ADR-331 · Localizar um chamado sem categoria, classificá-lo e depois corrigir a escolha. Conferir os filtros e a preservação do histórico e das mensagens.
- ADR-331 · Tentar consultar e reclassificar um chamado fora da fila autorizada. Conferir a recusa e a ausência do chamado nos resultados e totais.
- ADR-332 · Comparar dois chamados de importação, um com dúvida e outro com uma tarefa bloqueada. Conferir os rótulos e a ausência de prioridade automática pela resposta.
- ADR-332 · Revisar o impacto e definir a prioridade com o administrador geral. Conferir a preservação do relato original e a recusa de alteração de prioridade pelo autor ou por usuário sem acesso.
- ADR-333 · Verificar que o relato de impossibilidade de uso pelo autor não atribui prioridade crítica automaticamente.
- ADR-333 · Conferir a recusa de alteração pelo autor ou por usuário sem permissão. Verificar que classificar o chamado preserva a situação do atendimento.
- ADR-334 · Repetir a confirmação e a entrega. Conferir uma ocorrência no histórico e um aviso por destinatário autorizado.
- ADR-334 · Revogar o acesso antes da entrega ou após o aviso. Verificar a recusa de envio ou abertura, respectivamente. Conferir a abertura direta sem atribuição.
- ADR-335 · Confirmar a prioridade Crítica logo após a abertura e verificar o escalonamento imediato, independentemente do tempo de espera.
- ADR-335 · Conferir que a decisão não altera os prazos de encerramento e reabertura.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0826** — Revisar backend/src/finance/modules/administration e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [ADR-326](../../adr/ADR-326.md) · [ARQ-11-clients](../../architecture/ARQ-11-clients.md) · [ADR-327](../../adr/ADR-327.md) · [ADR-328](../../adr/ADR-328.md) · [ADR-329](../../adr/ADR-329.md) · [ADR-330](../../adr/ADR-330.md) · [ADR-331](../../adr/ADR-331.md) · [ADR-332](../../adr/ADR-332.md) · [ADR-333](../../adr/ADR-333.md) · [ADR-334](../../adr/ADR-334.md) · [ADR-335](../../adr/ADR-335.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
