# SPEC-577 — Evidências e explicações do assistente

```yaml
{
  "id": "SPEC-577",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-077.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/adr/ADR-078.md",
    "docs/adr/ADR-079.md",
    "docs/adr/ADR-080.md",
    "docs/adr/ADR-081.md",
    "docs/adr/ADR-082.md",
    "docs/adr/ADR-083.md",
    "docs/adr/ADR-084.md",
    "docs/adr/ADR-085.md",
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
    "TASK-0577": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-077",
    "ADR-078",
    "ADR-079",
    "ADR-080",
    "ADR-081",
    "ADR-082",
    "ADR-083",
    "ADR-084",
    "ADR-085"
  ],
  "requisitos": {
    "FR-001": "ADR-077 · O assistente financeiro prioriza a escolha explícita do usuário no pedido atual quando ela for clara, válida e autorizada. A divergência com uma preferência salva, por si só, dispensa uma pergunta adicional.",
    "FR-002": "ADR-078 · Quando o pedido omitir o cartão e houver várias opções possíveis, o assistente financeiro pergunta qual foi usado. Na lista do esclarecimento guiado, destacar como sugestão o cartão que o usuário definiu explicitamente como preferido. Exigir escolha ativa por seleção ou texto livre, sem pré-seleção.",
    "FR-003": "ADR-079 · Nas respostas do assistente sobre documentos, apresentar junto a cada informação relevante as referências aos trechos que a sustentam. Quando a informação depender de mais de uma fonte, preservar a associação com todas as fontes necessárias.",
    "FR-004": "ADR-080 · Quando fontes autorizadas apresentarem informações incompatíveis sobre o mesmo fato e as evidências forem insuficientes para determinar qual se aplica, o assistente mostra os dados lado a lado e explica a incerteza.",
    "FR-005": "ADR-081 · Quando o valor de um comprovante divergir do lançamento contabilizado, o assistente apresenta os valores com suas origens e oferece ajuda para investigar a diferença. Permitir consultar o lançamento e a fonte documental. Aplicar a REV-04 ao workspace, ao documento, às contas, aos movimentos e aos vínculos consultados.",
    "FR-006": "ADR-082 · Quando uma análise de leitura puder exceder o prazo de uma interação, o assistente apresenta o escopo e oferece iniciar uma tarefa persistente, reduzir o pedido ou cancelar. A execução extensa começa somente após o aceite do usuário e a validação do pedido pelo servidor.",
    "FR-007": "ADR-083 · Ao iniciar uma análise em segundo plano, o servidor registra o instante de referência e o mantém em todas as etapas, retomadas e novas tentativas da mesma execução. Exibir no resultado tanto o período solicitado quanto a data e a hora até as quais os dados eram conhecidos.",
    "FR-008": "ADR-084 · Atualizar uma análise concluída exige aceite para uma nova execução com instante de referência próprio. Preservar a identificação da análise anterior. Reutilizar apenas resultados intermediários verificáveis.",
    "FR-009": "ADR-085 · Acrescentar ao relatório atualizado um resumo das mudanças verificáveis entre duas execuções do mesmo período. Identificar os instantes de referência e permitir consultar os resultados e as evidências ainda autorizados."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Prioridade da escolha explícita no pedido atual.",
      "esperado": "Com Nubank salvo como preferência, informar uma compra no único cartão Itaú autorizado. Verificar que a prévia indica Itaú sem pergunta adicional e que a preferência permanece Nubank."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Destaque do cartão preferido sem pré-seleção.",
      "esperado": "Para “Gastei R$ 180 no crédito”, destacar o Nubank definido como preferido e manter todos os cartões sem seleção. Aguardar resposta antes de preparar a prévia."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Referências junto às afirmações documentais.",
      "esperado": "Em um contrato fictício, associar vencimento à página 2 e multa à página 5. Abrir cada referência na página correspondente."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Apresentação de divergências entre fontes documentais.",
      "esperado": "Apresentar duas versões fictícias de um contrato com vencimentos nos dias 5 e 10 para o mesmo período. Exibir as duas fontes e pedir a data antes de preparar um agendamento, mesmo se uma versão tiver sido enviada depois."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Conferência guiada de comprovantes e lançamentos.",
      "esperado": "Comparar R$ 980 no comprovante com R$ 1.000 no lançamento. Verificar que Financial calcula R$ 20 de diferença e que a consulta isolada não altera saldos ou vínculos."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Análises extensas do assistente em segundo plano.",
      "esperado": "Oferecer a comparação anual de comprovantes e lançamentos. Verificar que recusar a oferta não cria a tarefa e que reduzir o período atualiza o escopo antes do aceite."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Instante de referência das análises em segundo plano.",
      "esperado": "Iniciar às 10h uma análise com saldo de R$ 1.000. Importar às 10h10 uma tarifa de R$ 20 com efeito no período. Mantidos os demais fatos, verificar R$ 1.000 na execução original e R$ 980 em uma nova execução após a importação."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Reaproveitamento seletivo na atualização de análises.",
      "esperado": "Comparar a atualização seletiva com uma execução integral para o mesmo instante, escopo, permissões e configurações. Conferir valores, moedas, vínculos, cobertura, fontes e conclusões factuais. A redação pode variar."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Resumo das mudanças entre análises.",
      "esperado": "Adicionar cinco comprovantes. Se quatro resolverem pendências existentes e o quinto continuar em revisão, verificar que o resumo separa os documentos recebidos das quatro resoluções."
    }
  },
  "arquiteturas": [
    "ARQ-06.22",
    "ARQ-06.23",
    "ARQ-06.24",
    "ARQ-06.25",
    "ARQ-06.26",
    "ARQ-06.27",
    "ARQ-06.28",
    "ARQ-06.29",
    "ARQ-06.30"
  ]
}
```

## Objetivo e limites

Verificar as decisões de evidências e explicações do assistente. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-077 · Com dois cartões Itaú possíveis, pedir que o usuário identifique o cartão utilizado. Preservar os demais dados válidos.
- ADR-077 · Revogar o acesso ao cartão escolhido antes da confirmação. Bloquear a operação, solicitar nova escolha e verificar que o cartão preferido não foi usado automaticamente.
- ADR-078 · Aceitar “usei o Itaú” e apresentar a compra no cartão escolhido, mantendo a preferência anterior.
- ADR-078 · Verificar que um cartão usado com frequência, sem preferência explícita, aparece sem destaque. Repetir com acesso revogado à memória e conferir que a sugestão desaparece sem revelar dados privados.
- ADR-079 · Simular uma página inventada para a multa e ausência de outro trecho que a comprove. Exibir o vencimento fundamentado e indicar que a multa não pôde ser verificada.
- ADR-079 · Testar documento sem paginação e verificar que nenhuma página é inventada. Revogar o acesso entre a resposta e a abertura e verificar o bloqueio.
- ADR-080 · Verificar que vencimentos diferentes em períodos sucessivos claramente delimitados são identificados pelos respectivos períodos.
- ADR-080 · Revogar o acesso a uma fonte antes da resposta. Verificar que o resultado não revela o documento restrito nem presume a vigência da versão restante apenas por ser a única visível.
- ADR-081 · Com alocações válidas de R$ 980 e R$ 20 para o mesmo lançamento de R$ 1.000, verificar que o residual é zero e que nenhum ajuste duplicado é proposto.
- ADR-081 · Simular um comprovante associado ao movimento errado. Verificar que a conferência não desfaz o vínculo nem reverte o lançamento automaticamente.
- ADR-081 · Revogar o acesso a uma evidência antes da resposta. Omitir dados restritos e reavaliar as conclusões conforme o ADR-080.
- ADR-082 · Fechar o aplicativo após o aceite, reconectar e reenviar a mesma solicitação por falha de comunicação. Verificar que existe uma única execução, com o mesmo prazo e consumo acumulado.
- ADR-082 · Revogar acesso durante a análise e verificar que os resultados e as notificações não revelam conteúdo restrito. Confirmar que concluir ou cancelar a análise não altera lançamentos nem vínculos.
- ADR-083 · Receber um comprovante às 10h15 e retomar a execução original. Informar apenas que o comprovante não constava nos dados das 10h, sem afirmar que continua ausente.
- ADR-083 · Revogar o acesso a uma fonte e verificar que a consulta posterior não expõe seu conteúdo, sua existência nem conclusões dependentes de dados restritos.
- ADR-084 · Incluir um comprovante que afete uma conciliação de outro mês. Verificar a revisão das correspondências dependentes e a preservação das extrações válidas.
- ADR-084 · Alterar o perfil de extração de um tipo documental e verificar que os resultados dependentes da configuração anterior são refeitos.
- ADR-084 · Excluir um documento ou revogar o acesso e verificar que os totais e as conclusões não revelam dados restritos.
- ADR-084 · Simular dependências desconhecidas e verificar o reprocessamento integral dentro dos limites aplicáveis.
- ADR-085 · Com cobertura e critérios equivalentes, comparar R$ 2.500 e R$ 1.800 em divergências. Verificar a redução de R$ 700 calculada pelo motor financeiro. Não apresentar a redução como economia ou entrada de caixa.
- ADR-085 · Revogar o acesso a uma conta e verificar que a ausência das pendências não aparece como resolução. Omitir totais históricos ou diferenças que revelem valores restritos.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0577** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-077](../../adr/ADR-077.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ADR-078](../../adr/ADR-078.md) · [ADR-079](../../adr/ADR-079.md) · [ADR-080](../../adr/ADR-080.md) · [ADR-081](../../adr/ADR-081.md) · [ADR-082](../../adr/ADR-082.md) · [ADR-083](../../adr/ADR-083.md) · [ADR-084](../../adr/ADR-084.md) · [ADR-085](../../adr/ADR-085.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
