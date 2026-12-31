# SPEC-571 — Avaliação e regressão dos modelos

```yaml
{
  "id": "SPEC-571",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-071.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/adr/ADR-072.md",
    "docs/adr/ADR-073.md",
    "docs/adr/ADR-074.md",
    "docs/adr/ADR-075.md",
    "docs/adr/ADR-076.md",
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
    "TASK-0571": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-071",
    "ADR-072",
    "ADR-073",
    "ADR-074",
    "ADR-075",
    "ADR-076"
  ],
  "requisitos": {
    "FR-001": "ADR-071 · Bloquear por padrão, em produção, qualquer rota cuja revisão exata do modelo seja desconhecida. Admitir exceção explícita somente para tarefas de baixo impacto com resultado verificável, sem dados privados, ferramentas ou preparação de operações financeiras. A regra vale para a rota principal e para cada alternativa.",
    "FR-002": "ADR-072 · Cada exceção para modelo sem revisão identificável tem prazo configurável para a configuração, a tarefa e o ambiente aprovados. Notificar a administração antes do vencimento. A duração e a antecedência do aviso serão definidas na especificação.",
    "FR-003": "ADR-073 · Começar a avaliação de modelos generativos pelos candidatos elegíveis do Amazon Bedrock. Preservar a abstração de provedores e ampliar a comparação por tarefa quando houver necessidade demonstrada.",
    "FR-004": "ADR-074 · Avaliar cada configuração em duas etapas por tarefa, inclusive para rotas alternativas. Antes da rodada, versionar casos sintéticos em português brasileiro, critérios de avanço e interrupção, mínimos e amostras exigidas por dimensão. Aplicar o orçamento próprio de avaliação do ADR-073 e registrar versões e consumo conforme as REV-06 e REV-07.",
    "FR-005": "ADR-075 · Separar os casos sintéticos versionados por tarefa antes de ajustar prompts e configurações. A validação final integra a segunda etapa do ADR-074. Manter no mesmo grupo as variantes quase idênticas de um pedido, inclusive aquelas que mudam apenas nomes ou valores.",
    "FR-006": "ADR-076 · Definir uma base comum de repetições e ampliá-la conforme o risco de cada caso. Antes da rodada, versionar a classificação, as quantidades, os critérios de estabilidade e a forma de consolidar resultados. Aplicar o mesmo plano a todos os candidatos da tarefa, respeitando as regras de interrupção."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Exceções por tarefa para modelos sem revisão identificável.",
      "esperado": "Autorizar a reformulação de um texto público em um ambiente e verificar que a exceção não vale em outro ambiente nem para interpretar uma despesa."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Expiração automática das exceções de revisão de modelo.",
      "esperado": "Simular uma tentativa antes do vencimento e uma repetição no instante do vencimento. Bloquear a segunda mesmo que a notificação tenha falhado."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Avaliação inicial no Amazon Bedrock e expansão por necessidade.",
      "esperado": "Simular uma tarefa sem candidato elegível e verificar que a comparação se amplia para essa tarefa sem relaxar requisitos."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Triagem e avaliação completa de modelos por tarefa.",
      "esperado": "Interpretar uma compra de R$ 187,53 com dois cartões possíveis. Verificar a preservação do valor e da moeda e o pedido de esclarecimento sobre o cartão."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Casos reservados para validação final.",
      "esperado": "Conferir se duas compras que diferem apenas pelo valor ficaram no mesmo grupo."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Repetições por risco na avaliação de estabilidade.",
      "esperado": "Repetir uma compra de R$ 3.000 no Itaú em dez parcelas. Aceitar frases diferentes que preservem valor, moeda, cartão, parcelas e ação esperada."
    }
  },
  "arquiteturas": [
    "ARQ-06.16",
    "ARQ-06.17",
    "ARQ-06.18",
    "ARQ-06.19",
    "ARQ-06.20",
    "ARQ-06.21"
  ]
}
```

## Objetivo e limites

Verificar as decisões de avaliação e regressão dos modelos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-071 · Simular a troca de provedor e a perda da identificação de uma revisão. Verificar o bloqueio antes do envio e a preservação do histórico das tentativas anteriores.
- ADR-071 · Simular regressão crítica e verificar a suspensão inclusive como alternativa. A L11 permanece aberta até a verificação.
- ADR-072 · Verificar que uma avaliação aprovada sem renovação administrativa não libera a rota. Confirmar que renovar para uma tarefa não prorroga outra.
- ADR-072 · Testar o vencimento na rota principal e na alternativa. Sem destino elegível, verificar que nenhum conteúdo é enviado e que os resultados determinísticos autorizados continuam disponíveis. A L11 permanece aberta.
- ADR-073 · Diante de uma opção barata com falha crítica, impedir a habilitação. Se nenhum candidato atender aos critérios, preservar as funções determinísticas disponíveis.
- ADR-073 · Verificar que a inclusão de outro provedor na avaliação não o ativa em produção nem permite consumir o orçamento operacional.
- ADR-074 · Simular exposição de dados protegidos na triagem. Verificar o bloqueio mesmo com poucos casos executados.
- ADR-074 · Encerrar a rodada por limite de orçamento após uma triagem bem-sucedida e sem evidência suficiente para decidir. Verificar o estado inconclusivo e impedir a ativação.
- ADR-075 · Usar uma compra com cartão ambíguo no desenvolvimento e reservar um pedido em que o usuário corrige o cartão durante a conversa. Verificar se a resposta respeita a correção e preserva os outros campos.
- ADR-075 · Depois de ajustar o prompt com base nessa correção, verificar a inclusão do exemplo em regressão, sua substituição na validação e a preservação dos resultados anteriores.
- ADR-076 · Verificar que repetir o mesmo pedido mantém a contagem de um caso distinto e inclui o custo de todas as execuções.
- ADR-076 · Simular uma exposição de dados privados em uma única execução. Verificar o bloqueio mesmo quando as demais respostas estiverem corretas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0571** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-071](../../adr/ADR-071.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ADR-072](../../adr/ADR-072.md) · [ADR-073](../../adr/ADR-073.md) · [ADR-074](../../adr/ADR-074.md) · [ADR-075](../../adr/ADR-075.md) · [ADR-076](../../adr/ADR-076.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
