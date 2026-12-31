# SPEC-599 — Inferência de padrões e suspensão

```yaml
{
  "id": "SPEC-599",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-099.md",
    "docs/architecture/ARQ-07-memory.md",
    "docs/adr/ADR-100.md",
    "docs/adr/ADR-101.md",
    "docs/adr/ADR-102.md",
    "docs/adr/ADR-103.md",
    "docs/adr/ADR-104.md",
    "docs/adr/ADR-105.md",
    "docs/ai/STRATEGY.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0599": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-099",
    "ADR-100",
    "ADR-101",
    "ADR-102",
    "ADR-103",
    "ADR-104",
    "ADR-105"
  ],
  "requisitos": {
    "FR-001": "ADR-099 · Ao excluir uma memória pessoal, oferecer duas escolhas na central e nos controles contextuais. Explicar o efeito e o alcance antes da confirmação. Um pedido simples de exclusão não ativa o bloqueio.",
    "FR-002": "ADR-100 · O assistente pode responder a um pedido explícito de sugestão para o item indicado mesmo com o bloqueio pessoal ativo. Informar que o bloqueio continua valendo. A exceção termina com o pedido.",
    "FR-003": "ADR-101 · Definir no perfil versionado da tarefa os critérios de prioridade e desempate entre memórias opcionais. Intelligence aplica a seleção no servidor para cada etapa, respeitando os limites de execução e as REV-04, REV-06 e REV-07.",
    "FR-004": "ADR-102 · Quando o usuário deixa uma sugestão proativa opcional sem resposta, o assistente aguarda um intervalo definido pelo tipo de sugestão antes de voltar a oferecê-la. A espera se aplica à mesma proposta para o mesmo usuário, workspace e contexto.",
    "FR-005": "ADR-103 · O assistente apresenta no máximo uma sugestão proativa opcional por interação com o usuário. Entre as elegíveis, prioriza a mais relevante para a tarefa atual. Se nenhuma for pertinente, conclui o pedido sem acrescentar uma sugestão.",
    "FR-006": "ADR-104 · A UX-18 reúne sugestões proativas e aprendizado pessoal no mesmo painel. Mostrar o espaço atual e, para cada controle, estado, efeito e ação independente de pausa ou retomada. Explicar que as atividades abrangidas pela suspensão do aprendizado permanecem excluídas após a retomada.",
    "FR-007": "ADR-105 · A UX-18 reúne sugestões proativas e aprendizado pessoal no mesmo painel. Mostrar o espaço atual e, para cada controle, estado, efeito e ação independente de pausa ou retomada. Explicar que as atividades abrangidas pela suspensão do aprendizado permanecem excluídas após a retomada."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Bloqueio pessoal de sugestões após excluir uma memória.",
      "esperado": "Excluir sem bloquear e reprocessar o histórico anterior. Conferir que o padrão permanece descartado. Avaliar uma nova sugestão somente com evidências posteriores suficientes."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Sugestão pontual durante um bloqueio pessoal.",
      "esperado": "Com o bloqueio ativo, mencionar uma compra e depois pedir uma categoria para ela. Verificar que a sugestão aparece apenas após o pedido e que outra compra do mesmo fornecedor permanece sem sugestão automática."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Prioridade das memórias opcionais por tarefa.",
      "esperado": "Com espaço para uma única memória opcional, comparar a seleção em duas tarefas com prioridades diferentes. Repetir um empate com os mesmos dados e a mesma versão dos critérios."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Intervalo por tipo para repetir sugestões ignoradas.",
      "esperado": "Ignorar a oferta de salvar uma preferência para um fornecedor. Registrar outra compra desse fornecedor durante a espera e verificar que a oferta permanece ausente. Conferir que o intervalo não se estende a outro membro ou workspace."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar No máximo uma sugestão proativa opcional por interação.",
      "esperado": "Ao classificar uma compra, oferecer salvar a preferência para o fornecedor e omitir a proposta de ajustar o resumo mensal. Verificar que somente a oferta exibida pode iniciar o intervalo se ignorada."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Pausa pessoal das sugestões proativas por workspace.",
      "esperado": "Pausar durante uma tarefa e conferir que a sugestão pendente permanece oculta. Verificar que outro membro do mesmo espaço e o mesmo usuário em outro espaço mantêm seus estados anteriores."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Suspensão do aprendizado de padrões pessoais por workspace.",
      "esperado": "Suspender o aprendizado durante uma viagem e manter as sugestões ativas. Conferir que as despesas integram os totais e o relatório solicitado, sem reforçar hábitos pessoais."
    }
  },
  "arquiteturas": [
    "ARQ-07.09",
    "ARQ-07.10",
    "ARQ-07.11",
    "ARQ-07.12",
    "ARQ-07.13",
    "ARQ-07.14",
    "ARQ-07.15"
  ]
}
```

## Objetivo e limites

Verificar as decisões de inferência de padrões e suspensão. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-099 · Bloquear durante uma tarefa e conferir que o resultado pendente é omitido. Verificar que outro fornecedor, outro espaço e outro membro permanecem fora do bloqueio do exemplo.
- ADR-099 · Remover o bloqueio na central e conferir que a memória excluída continua ausente e os lançamentos permanecem intactos.
- ADR-100 · Apresentar duas compras e perguntar “Qual categoria você sugere para essa?”. Se faltar uma referência inequívoca, esclarecer o item antes de responder.
- ADR-100 · Revogar o acesso à compra antes da resposta. Verificar que nenhum dado restrito é revelado. Conferir que uma consulta isolada mantém o lançamento e o bloqueio intactos.
- ADR-101 · Esgotar o espaço opcional e verificar que o bloqueio e a exceção pontual continuam valendo. Reduzir o limite abaixo do necessário aos dados obrigatórios e conferir que a chamada é interrompida.
- ADR-101 · Revogar o acesso à fonte da memória de maior prioridade antes de uma nova etapa. Verificar que a memória e sua justificativa ficam fora do contexto.
- ADR-102 · Solicitar ajuda durante o intervalo e verificar que o assistente responde sem salvar uma preferência nem dispensar a confirmação de mudanças financeiras.
- ADR-102 · Revogar o acesso à fonte ou bloquear a sugestão durante a espera. Verificar que o fim do intervalo não autoriza a reapresentação.
- ADR-103 · Revogar o acesso à origem de uma proposta oculta antes da próxima interação. Conferir que ela permanece ausente.
- ADR-103 · Solicitar três sugestões diretamente e verificar que a resposta pode incluir as três. Confirmar que nenhuma alteração financeira é efetivada sem prévia e aceite.
- ADR-104 · Durante a pausa, solicitar ajuda e verificar que o assistente responde, preserva a confirmação da operação e mantém a pausa ativa. Conferir a entrega de um alerta já configurado.
- ADR-104 · Retomar após várias interações. Conferir que sugestões antigas não aparecem em lote e que um bloqueio específico continua vigente.
- ADR-105 · Retomar e reprocessar um período misto em segundo plano. Conferir que as despesas excluídas não influenciam o padrão nem por meio de agregados. Verificar o isolamento entre usuários e espaços.
- ADR-105 · Durante a suspensão, salvar uma preferência explicitamente e revogar o acesso a uma fonte anterior. Verificar que a preferência permanece salva e que os padrões dependentes da fonte restrita deixam de ser usados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0599** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-099](../../adr/ADR-099.md) · [ARQ-07-memory](../../architecture/ARQ-07-memory.md) · [ADR-100](../../adr/ADR-100.md) · [ADR-101](../../adr/ADR-101.md) · [ADR-102](../../adr/ADR-102.md) · [ADR-103](../../adr/ADR-103.md) · [ADR-104](../../adr/ADR-104.md) · [ADR-105](../../adr/ADR-105.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
