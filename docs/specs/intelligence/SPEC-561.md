# SPEC-561 — Consumo, limites e ferramentas

```yaml
{
  "id": "SPEC-561",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-061.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/adr/ADR-062.md",
    "docs/adr/ADR-063.md",
    "docs/adr/ADR-064.md",
    "docs/adr/ADR-065.md",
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
    "TASK-0561": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-061",
    "ADR-062",
    "ADR-063",
    "ADR-064",
    "ADR-065"
  ],
  "requisitos": {
    "FR-001": "ADR-061 · Antes de enviar uma chamada generativa, o servidor reserva uma estimativa de custo nos limites aplicáveis à execução e ao workspace. Trata-se de controle operacional de IA, independente das reservas financeiras pessoais. Manter separado o orçamento das avaliações.",
    "FR-002": "ADR-062 · Conciliar a reserva de orçamento de inferência pela identidade da tentativa. O controle é operacional e independente das movimentações financeiras dos usuários. O descarte do conteúdo após a transição manual preserva a conciliação da tentativa.",
    "FR-003": "ADR-063 · A FEATURE 31 permite administrar perfis versionados por tarefa. Intelligence aplica os limites na orquestração e registra a versão efetiva, o consumo acumulado e o motivo de eventual interrupção, conforme as REV-06 e REV-07.",
    "FR-004": "ADR-064 · Intelligence mantém um catálogo centralizado e versionado de ferramentas (Tool Registry) dentro do backend modular. Cada ferramenta usa o contrato público do domínio responsável. O catálogo registra identificador, nome, descrição, versão, domínio, entradas, saídas, permissões, tipo de efeito, limites, regras de validação e situação ativa ou inativa.",
    "FR-005": "ADR-065 · Intelligence aplica uma camada comum de validação aos esquemas versionados de entrada e saída de cada ferramenta do catálogo. Os domínios mantêm as regras de negócio e os cálculos em seus serviços públicos, conforme as REV-03, REV-04 e REV-07."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Reserva prévia do orçamento de inferência por tentativa.",
      "esperado": "Com US$ 1,00 disponíveis, três tentativas simultâneas estimadas em US$ 0,50 cada permitem duas reservas antes das respostas. A terceira depende de nova verificação. Após consumos de US$ 0,20 e US$ 0,30, restam US$ 0,50 disponíveis. Reprocessar qualquer um dos resultados mantém esse saldo."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Conciliação automática do consumo de IA com revisão de exceções.",
      "esperado": "Uma reserva de US$ 0,50 seguida de confirmação de US$ 0,32 libera US$ 0,18. Receber o mesmo resultado duas vezes ou em paralelo com a revisão manual não pode produzir dois acertos."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Limites de execução de IA por tarefa.",
      "esperado": "Com uma única chamada restante, duas subtarefas simultâneas podem consumir, juntas, no máximo essa chamada. Trocar de rota não restaura a cota."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Catálogo de ferramentas de IA com seleção por etapa.",
      "esperado": "Consultar o saldo livre sem oferecer ferramentas de preparação de ações. Ao solicitar uma simulação de reserva, reavaliar o conjunto permitido e manter os contadores da execução."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Validação comum dos contratos de ferramentas e regras por domínio.",
      "esperado": "Uma despesa de R$ 187,53 deve chegar ao contrato monetário como valor decimal 187.53 em BRL. Recusar o valor escrito por extenso no campo decimal da ferramenta. O usuário pode continuar usando linguagem natural."
    }
  },
  "arquiteturas": [
    "ARQ-06.06",
    "ARQ-06.07",
    "ARQ-06.08",
    "ARQ-06.09",
    "ARQ-06.10"
  ]
}
```

## Objetivo e limites

Verificar as decisões de consumo, limites e ferramentas. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-061 · A RN-05.01 exige margem simultânea nas cotas diárias e mensais de IA por usuário, finalidade e workspace. Renovar pelos dias e meses civis em UTC, sem acumular sobras. Reservar em todos os limites aplicáveis na mesma transação e conciliar nos períodos de origem sem duplicar o gasto. Limites numéricos e políticas comerciais continuam em aberto.
- ADR-062 · Uma fatura mensal agregada mantém a pendência individual. A expiração do prazo gera notificação sem liberar a reserva.
- ADR-062 · Para US$ 0,32 já contabilizados, uma cobrança divergente de US$ 0,35 exige revisão. Se validada, acrescentar apenas US$ 0,03 ao consumo.
- ADR-063 · Quando o prazo do pedido for menor que o do perfil, respeitar o prazo do pedido.
- ADR-063 · Se a simulação de viagem estiver concluída e faltar orçamento para a explicação, mostrar os resultados autorizados de Planning e indicar a explicação pendente.
- ADR-064 · Revogar o acesso ao projeto ou desativar a ferramenta entre seleção e chamada. Bloquear a execução sem expor os dados protegidos.
- ADR-064 · Verificar que uma proposta de reserva não altera saldos e que o modelo não pode confirmar a própria proposta.
- ADR-065 · Recusar uma chamada que tente definir privilégios administrativos ou substituir o workspace autenticado.
- ADR-065 · Se dois cartões autorizados corresponderem ao pedido, solicitar a escolha do usuário. O ADR-066 define a escolha guiada com texto livre.
- ADR-065 · Se o serviço devolver o saldo sem a moeda obrigatória, bloquear o resultado incompleto. Não presumir a moeda nem pedir ao usuário que corrija uma falha do serviço.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0561** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-061](../../adr/ADR-061.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ADR-062](../../adr/ADR-062.md) · [ADR-063](../../adr/ADR-063.md) · [ADR-064](../../adr/ADR-064.md) · [ADR-065](../../adr/ADR-065.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
