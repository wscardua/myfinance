# SPEC-591 — Memória pessoal e preferências

```yaml
{
  "id": "SPEC-591",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-091.md",
    "docs/architecture/ARQ-07-memory.md",
    "docs/adr/ADR-092.md",
    "docs/adr/ADR-093.md",
    "docs/adr/ADR-094.md",
    "docs/adr/ADR-095.md",
    "docs/adr/ADR-096.md",
    "docs/adr/ADR-097.md",
    "docs/adr/ADR-098.md",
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
    "TASK-0591": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-091",
    "ADR-092",
    "ADR-093",
    "ADR-094",
    "ADR-095",
    "ADR-096",
    "ADR-097",
    "ADR-098"
  ],
  "requisitos": {
    "FR-001": "ADR-091 · O assistente pode usar um padrão inferido para oferecer uma sugestão de baixo impacto antes que o usuário confirme uma regra permanente. A sugestão deve ser identificada, explicável e descartável. A personalização respeita a memória estruturada da ARQ-04.",
    "FR-002": "ADR-092 · Para as sugestões de baixo impacto, aplicar critérios verificáveis e versionados por tarefa. Avaliar conjuntamente frequência, consistência, atualidade, volume de observações independentes, correções, contexto e qualidade da origem. Padrões antigos podem perder relevância. A proporção de escolhas coincidentes, isoladamente, não determina se o assistente deve sugerir.",
    "FR-003": "ADR-093 · Reavaliar os padrões inferidos quando houver mudanças relevantes ou expirar sua validade. Antes de usar ou explicar um padrão, Intelligence verifica as dependências, a versão dos critérios de confiança, a validade temporal e as permissões atuais. Aplicar as REV-03, REV-04 e REV-07 também ao processamento em segundo plano.",
    "FR-004": "ADR-094 · Por padrão, uma orientação de apresentação vale para o pedido atual. Quando o usuário solicitar explicitamente, o assistente pode mantê-la nos pedidos seguintes da mesma conversa, vinculada ao usuário e ao workspace atuais. Indicar o alcance da orientação e permitir consultá-la ou removê-la.",
    "FR-005": "ADR-095 · Cada usuário pode definir um padrão pessoal de comunicação e salvar exceções de apresentação para um workspace específico. A exceção persiste entre conversas daquele usuário no espaço escolhido. Em um espaço compartilhado, cada membro mantém suas próprias preferências, conforme a ARQ-04.",
    "FR-006": "ADR-096 · Manter as regras de classificação individuais privadas por padrão. Permitir que um membro autorizado publique uma regra de sugestão de categoria no workspace após revisar e confirmar o conteúdo e o destino. Distinguir a escolha para um lançamento, a criação de uma regra pessoal, a publicação no espaço e o descarte da sugestão.",
    "FR-007": "ADR-097 · Se uma regra pessoal e uma regra compartilhada sugerirem categorias diferentes e não houver escolha clara, pedir esclarecimento. Permitir escolher uma das categorias autorizadas ou indicar outra. Depois de resolver o item atual, oferecer separadamente a opção de salvar uma preferência pessoal para futuras ocorrências do mesmo conflito.",
    "FR-008": "ADR-098 · Disponibilizar a central Minhas Memórias na personalização e manter os controles na conversa com o assistente e nas telas de origem. O usuário pode pesquisar, consultar, corrigir e excluir memórias autorizadas sem localizar a conversa original."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Sugestões de baixo impacto com base em padrões inferidos.",
      "esperado": "Sugerir Alimentação em uma compra de supermercado. Aceitar a categoria para o item e verificar que nenhuma regra permanente foi criada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Critérios de confiança por tipo de sugestão.",
      "esperado": "Importar uma compra pelo extrato e pelo comprovante. Verificar que a mesma operação não gera duas observações independentes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Reavaliação de padrões por eventos e validade temporal.",
      "esperado": "Corrigir uma compra duplicada e verificar que a próxima sugestão considera uma única observação ou permanece indisponível até a revisão."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Orientações temporárias de apresentação por pedido ou conversa.",
      "esperado": "Solicitar “Nesta conversa, responda em tópicos”. Pedir uma explicação em texto corrido apenas para a segunda consulta e verificar o retorno aos tópicos na terceira."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Preferências pessoais de apresentação por workspace.",
      "esperado": "Definir respostas curtas como padrão global e tabelas no espaço familiar. Verificar que as tabelas continuam resumidas e que outro membro conserva seu próprio formato."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Compartilhamento explícito de regras de classificação.",
      "esperado": "Publicar no espaço familiar uma regra que sugira Moradia para contas de energia. Verificar que outro membro autorizado recebe a sugestão sem acesso às compras ou conversas pessoais do autor."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Preferência pessoal para conflitos recorrentes de classificação.",
      "esperado": "Com Moradia sugerida pela regra familiar e Serviços pela pessoal, escolher Serviços somente desta vez. Na próxima ocorrência sem indicação explícita, verificar que o assistente pergunta novamente."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Central Minhas Memórias e controles na conversa.",
      "esperado": "Localizar uma preferência de classificação pelo filtro de workspace e removê-la. Verificar que as duas regras originais e os lançamentos anteriores permanecem intactos."
    }
  },
  "arquiteturas": [
    "ARQ-07.01",
    "ARQ-07.02",
    "ARQ-07.03",
    "ARQ-07.04",
    "ARQ-07.05",
    "ARQ-07.06",
    "ARQ-07.07",
    "ARQ-07.08"
  ]
}
```

## Objetivo e limites

Verificar as decisões de memória pessoal e preferências. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-091 · Escolher Limpeza apenas para outra compra. Conferir que as demais compras permanecem intactas. Descartar o padrão e verificar que a mesma inferência deixa de ser usada.
- ADR-091 · Revogar o acesso à conta de origem ou trocar de workspace. Verificar que a sugestão e sua justificativa não revelam o histórico restrito.
- ADR-092 · Exibir repetidamente uma categoria sem resposta do usuário. Verificar que a confiança não aumenta por causa dessas exibições.
- ADR-092 · Comparar um histórico estável de abastecimentos com compras recentes de combustível e de conveniência no mesmo posto. Quando a origem não distinguir os contextos, verificar que o assistente pede a categoria sem induzir uma escolha.
- ADR-093 · A MD-15 registra os vínculos entre cada versão da memória e suas fontes em intelligence.memory_sources. Revalidar a autorização antes de usar ou explicar o padrão. A perda de acesso bloqueia imediatamente o uso das inferências dependentes, mesmo antes da reavaliação em segundo plano.
- ADR-093 · Simular a expiração de um padrão de pagamentos de academia sem novos lançamentos. Verificar que a ausência de pagamentos não cancela a recorrência nem comprova o cancelamento da matrícula.
- ADR-093 · Revogar acesso ou descartar o padrão durante uma reavaliação. Verificar que o resultado anterior não reaparece na sugestão nem em sua explicação.
- ADR-094 · Remover a orientação e conferir que a preferência salva continua intacta. Abrir outra conversa e trocar de workspace sem transportar a orientação temporária.
- ADR-094 · Pedir respostas resumidas e iniciar uma compra. Verificar que o cartão de outro pedido não é selecionado automaticamente e que a confirmação financeira continua obrigatória.
- ADR-095 · Pedir texto corrido em uma única consulta e verificar o retorno às tabelas na seguinte. Abrir nova conversa no mesmo espaço e verificar a persistência do formato local.
- ADR-095 · Remover a exceção e conferir o retorno ao formato global vigente. Verificar que as preferências dos demais membros permanecem intactas.
- ADR-096 · Recusar a publicação por um membro sem permissão ou com referência a um recurso privado. Revogar o acesso à categoria e verificar que a sugestão deixa de aparecer.
- ADR-096 · Diante de conflito entre regras, solicitar esclarecimento. Confirmar que uma escolha pontual preserva as duas regras e os lançamentos anteriores.
- ADR-096 · Desativar a regra compartilhada e verificar que a regra pessoal continua disponível somente ao seu titular.
- ADR-097 · Salvar a preferência por Serviços e verificar que a sugestão vale apenas para o titular naquele workspace. Escolher outra categoria pontualmente e conferir que as regras e a preferência permanecem intactas.
- ADR-097 · Remover a preferência, alterar uma regra ou revogar acesso à categoria em cenários separados. Verificar que a escolha anterior não é aplicada sem revalidação e que dados restritos não são revelados.
- ADR-098 · A MD-15 registra os vínculos entre cada versão da memória e suas fontes em intelligence.memory_sources. Revalidar a autorização antes de usar ou explicar o padrão. A perda de acesso bloqueia imediatamente o uso das inferências dependentes, mesmo antes da reavaliação em segundo plano.
- ADR-098 · Corrigir uma preferência na conversa e conferir o resultado na central. Solicitar a exclusão de uma preferência ambígua e verificar que nenhum item é removido antes do esclarecimento.
- ADR-098 · Revogar o acesso à fonte após abrir a central. Conferir que a busca, os detalhes e a explicação do assistente não revelam o conteúdo restrito.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0591** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-091](../../adr/ADR-091.md) · [ARQ-07-memory](../../architecture/ARQ-07-memory.md) · [ADR-092](../../adr/ADR-092.md) · [ADR-093](../../adr/ADR-093.md) · [ADR-094](../../adr/ADR-094.md) · [ADR-095](../../adr/ADR-095.md) · [ADR-096](../../adr/ADR-096.md) · [ADR-097](../../adr/ADR-097.md) · [ADR-098](../../adr/ADR-098.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
