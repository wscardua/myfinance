# SPEC-556 — Orquestração e seleção de modelos

```yaml
{
  "id": "SPEC-556",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-056.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/adr/ADR-057.md",
    "docs/adr/ADR-058.md",
    "docs/adr/ADR-059.md",
    "docs/adr/ADR-060.md",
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
    "TASK-0556": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-056",
    "ADR-057",
    "ADR-058",
    "ADR-059",
    "ADR-060"
  ],
  "requisitos": {
    "FR-001": "ADR-056 · Intelligence coordena o assistente financeiro dentro do backend modular. A aplicação controla a execução e usa os contratos públicos dos domínios e a abstração de provedores. As três formas de atendimento podem ser combinadas conforme a necessidade do pedido.",
    "FR-002": "ADR-057 · Após a orquestração híbrida identificar a necessidade de geração, Intelligence seleciona o modelo por regras explícitas e versionadas. O roteador é um componente lógico do backend modular. Usa a abstração de provedores e preserva a prioridade do Amazon Bedrock em produção. Dispensa um serviço separado ou outra inferência para escolher a rota.",
    "FR-003": "ADR-058 · Adotar um componente lógico de avaliação de IA no backend modular. Avaliar cada candidato nas tarefas em que poderá atuar, inclusive como alternativa de roteamento. Iniciar com casos sintéticos em português brasileiro, cobrindo pedidos completos, ambíguos e incompletos. Definir critérios de aceitação antes das medições. Usar os mesmos casos e critérios para comparar candidatos na mesma tarefa.",
    "FR-004": "ADR-059 · Avaliar a aptidão de cada configuração de modelo por tarefa, inclusive nas rotas alternativas. Antes de medir, versionar as dimensões obrigatórias, a forma de medição, os mínimos, os casos exigidos e a amostra necessária por dimensão. A FEATURE 31 permite configurar esses critérios respeitando a REV-07. Alterações administrativas não podem enfraquecer controles de autorização, privacidade ou integridade financeira.",
    "FR-005": "ADR-060 · A MD-20 compartilha o histórico de versões e ativações em Administration. Rotas e cotas mantêm campos próprios. Vincular cada tentativa às versões aplicadas e preservar o consumo e as reservas ao trocar a política."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Orquestração híbrida de pedidos de IA.",
      "esperado": "Consultar um saldo com a intenção já identificada e o LLM indisponível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Roteamento de modelos generativos por tarefa.",
      "esperado": "Excluir um destino mais barato sem autorização para os dados, antes do envio de qualquer conteúdo."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Avaliação de modelos com casos versionados por tarefa.",
      "esperado": "Combinar verificações automáticas de valores, campos, formatos e chamadas de ferramentas com revisão humana de respostas abertas. Avaliar interpretação, extração, classificação, conversação, planejamento, uso de ferramentas e fundamentação em documentos autorizados. Preservar os perfis por tipo documental."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Critérios mínimos independentes por tarefa.",
      "esperado": "As falhas críticas do ADR-058 bloqueiam a rota afetada até correção e nova avaliação, mesmo quando a amostra é incompleta. Para aprovação, exigir evidências suficientes e cumprimento de todos os mínimos da tarefa. Preservar resultados anteriores com as versões avaliadas. Um modelo pode estar apto para classificação e inapto para extração."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Ativação administrativa de rotas de IA por tarefa e ambiente.",
      "esperado": "Aprovar uma versão para classificação e deixar sua avaliação de projeções inconclusiva. Permitir ativar somente a classificação no ambiente escolhido."
    }
  },
  "arquiteturas": [
    "ARQ-06.01",
    "ARQ-06.02",
    "ARQ-06.03",
    "ARQ-06.04",
    "ARQ-06.05"
  ]
}
```

## Objetivo e limites

Verificar as decisões de orquestração e seleção de modelos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-056 · Aplicar as REV-03 a REV-08. Restringir as ferramentas por finalidade e verificar parâmetros, usuário, workspace e recursos a cada chamada. A mesma autorização abrange histórico, dados derivados, documentos, memória e tarefas em segundo plano.
- ADR-056 · No exemplo da viagem, interromper a simulação após obter o saldo. Mostrar apenas o resultado autorizado e indicar a comparação pendente. Nenhuma reserva é criada.
- ADR-056 · Revogar o acesso ao projeto entre etapas e verificar que a chamada seguinte e a resposta respeitam a revogação.
- ADR-056 · Induzir propostas repetidas de uma ferramenta e verificar que a execução é interrompida dentro dos limites.
- ADR-056 · O ADR-057 define o roteamento por tarefa. A escolha de modelos concretos permanece aberta. Estes cenários ainda exigem testes no produto.
- ADR-057 · Diante de indisponibilidade do primeiro destino, verificar que uma alternativa sem a capacidade exigida ou acima do orçamento não recebe a solicitação.
- ADR-057 · Confirmar que uma explicação indisponível preserva os resultados autorizados calculados por Planning e que a execução identifica a política utilizada.
- ADR-057 · O ADR-058 define a avaliação das rotas principais e alternativas. Ambas exigem ativação administrativa e ficam indisponíveis para novas chamadas em caso de suspensão. As lacunas L01, L04, L06 e L11 continuam abertas.
- ADR-058 · Bloquear a rota afetada até correção e nova avaliação em caso de exposição de dados privados, violação de autorização, alteração indevida de valores financeiros, execução sem confirmação ou falha crítica no contrato de uma ferramenta. Uma vantagem de custo ou qualidade média não compensa essas falhas.
- ADR-060 · Suspender a versão ativa e verificar que o roteador também a exclui das alternativas. Recusar a restauração de uma versão que perdeu autorização.
- ADR-060 · Conferir a trilha de uma troca e de seu retorno, identificando a configuração usada por cada execução.
- ADR-060 · A decisão define o processo. Nenhum modelo foi ativado ou testado nesta revisão.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0556** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-056](../../adr/ADR-056.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ADR-057](../../adr/ADR-057.md) · [ADR-058](../../adr/ADR-058.md) · [ADR-059](../../adr/ADR-059.md) · [ADR-060](../../adr/ADR-060.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
