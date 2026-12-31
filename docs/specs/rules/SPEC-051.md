# SPEC-051 — Núcleo financeiro

```yaml
{
  "id": "SPEC-051",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/business-rules/01-nucleo-financeiro.md",
    "docs/business-rules/REVIEW.md",
    "docs/adr/ADR-016.md",
    "docs/adr/ADR-020.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-026.md",
    "docs/adr/ADR-028.md",
    "docs/adr/ADR-033.md",
    "docs/adr/ADR-034.md",
    "docs/adr/ADR-036.md",
    "docs/adr/ADR-037.md",
    "docs/adr/ADR-039.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-044.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-048.md",
    "docs/adr/ADR-054.md",
    "docs/adr/ADR-055.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/features/FEATURE-02.md",
    "docs/features/FEATURE-07.md",
    "docs/features/FEATURE-08.md",
    "docs/ux/33-devolucoes.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "security"
  ],
  "tarefas": {
    "TASK-0051": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "RN-01.01",
    "RN-01.02",
    "RN-01.03"
  ],
  "requisitos": {
    "FR-001": "RN-01.01 · Manter a data por padrão. Para cada série, permitir antecipar sábados e domingos para a sexta-feira anterior ou adiá-los para a segunda-feira seguinte. Calcular cada ocorrência a partir do dia original da série. Se o dia não existir, usar o último dia do mês. Só então aplicar a preferência de fim de semana. Aplicar apenas às previsões geradas, conforme as datas civis. Preservar ajustes manuais individuais e priorizar o vencimento confirmado pelo emissor. Não presumir feriados, pagamentos ou mudança de competência. Se a data ajustada atravessar o mês, preservar a identidade da ocorrência.",
    "FR-002": "RN-01.02 · Calcular o custo médio ponderado móvel por conta e moeda. Preservar o histórico de cada aquisição. Para consolidar posições autorizadas da mesma moeda e base de avaliação, dividir a soma dos custos remanescentes pela quantidade total positiva. Contar cada parcela em trânsito uma única vez.",
    "FR-003": "RN-01.03 · Admitir até uma publicação cambial diária perdida conforme o calendário do par. Para criptoativos, aceitar preço com até 24 horas entre a referência e o corte da avaliação. Exibir fonte, data e defasagem. Para câmbio, aplicar a tolerância apenas à taxa direta anterior após esgotar as alternativas vigentes. Sem calendário definido, não estender a validade. Se houver preço e câmbio, validar cada um separadamente. Respeitar o instante de conhecimento e o corte da avaliação.",
    "FR-004": "Contas e saldos",
    "FR-005": "Receitas e despesas",
    "FR-006": "Reservas e saldo livre",
    "FR-007": "Transferências",
    "FR-008": "Recorrências",
    "FR-009": "Cartões",
    "FR-010": "Moedas",
    "FR-011": "Criptoativos",
    "FR-012": "Correções"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Deslocar data de domingo nas três políticas.",
      "esperado": "Manter domingo por padrão, sexta anterior por antecipação e segunda seguinte por adiamento."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Transferir moeda entre contas próprias.",
      "esperado": "Valor transferido conserva o custo histórico na consolidação, sem ganho artificial."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Comparar preço cripto de 24 h com outro mais antigo.",
      "esperado": "Só o primeiro atende ao limite temporal. Sem referência elegível, indicar cobertura parcial."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Conferir contas e saldos no bloco 1.",
      "esperado": "O livro financeiro fundamenta os saldos. Uma conta consolidadora soma as subcontas autorizadas e incluídas uma única vez, sem receber lançamentos próprios."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Conferir receitas e despesas no bloco 1.",
      "esperado": "Separar competência e caixa. Permitir lançamento manual sem categoria ou fornecedor. Classificar depois preserva o saldo. Uma baixa parcial reduz o compromisso pelo valor alocado e mantém apenas o residual em aberto."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Conferir reservas e saldo livre no bloco 1.",
      "esperado": "Aplicar D − R − (C − V) até o corte escolhido. D representa recursos próprios disponíveis, R as reservas ativas, C os compromissos confirmados em aberto até o corte e V a cobertura explícita entre R e C. Excluir crédito e trânsito de D."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Conferir transferências no bloco 1.",
      "esperado": "O principal transferido entre contas próprias consolidadas não gera receita ou despesa. Separar encargos. Se a saída anteceder o recebimento, manter recursos em trânsito fora do saldo livre."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Conferir recorrências no bloco 1.",
      "esperado": "Identificar cada ocorrência pela série e posição original. Preservar exceções e liquidações. Nas despesas variáveis, usar valor manual ou média das três últimas ocorrências comparáveis liquidadas. A confirmação do compromisso substitui a previsão correspondente."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Conferir cartões no bloco 1.",
      "esperado": "Contar limites compartilhados uma vez. A fatura inclui parcelas e encargos vinculados. Seu pagamento não reconhece de novo a compra. Simular antecipação não altera a cobrança e antecipar a cobrança não comprova pagamento."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Conferir moedas no bloco 1.",
      "esperado": "Balancear por moeda. Preservar valores liquidados. Usar precisão decimal e o arredondamento interno aprovado, respeitando exceções documentadas. Se faltar cotação elegível, identificar a parcela sem conversão."
    },
    "CT-011": {
      "rev": 1,
      "cobre": [
        "FR-011"
      ],
      "acao": "Conferir criptoativos no bloco 1.",
      "esperado": "Controlar quantidades por ativo, com taxas discriminadas e sem custódia. Variação de preço não gera movimento de caixa. Preço indisponível não equivale a valor zero."
    },
    "CT-012": {
      "rev": 1,
      "cobre": [
        "FR-012"
      ],
      "acao": "Conferir correções no bloco 1.",
      "esperado": "Preservar o lançamento original mediante reversão vinculada. Se um efeito atingir período fechado, bloquear a operação inteira. Repetir a mesma intenção não duplica efeitos."
    }
  }
}
```

## Objetivo e limites

Aplicar as regras do bloco em todos os casos de uso que alterem o resultado.

## Fluxo e invariantes

### RN-01.01 · Calendário de recorrências

Manter a data por padrão. Para cada série, permitir antecipar sábados e domingos para a sexta-feira anterior ou adiá-los para a segunda-feira seguinte. Calcular cada ocorrência a partir do dia original da série. Se o dia não existir, usar o último dia do mês. Só então aplicar a preferência de fim de semana. Aplicar apenas às previsões geradas, conforme as [datas civis](../../adr/ADR-048.md). Preservar ajustes manuais individuais e priorizar o vencimento confirmado pelo emissor. Não presumir feriados, pagamentos ou mudança de competência. Se a data ajustada atravessar o mês, preservar a identidade da ocorrência.

### Exemplos de verificação

- Série mensal no dia 31, mantendo fins de semana. Em 2027, os vencimentos previstos são 31 de janeiro, 28 de fevereiro e 31 de março. Em fevereiro de 2028, usar dia 29.
- Com adiamento para segunda, 28 de fevereiro de 2027 cai em domingo e passa para 1º de março. A ocorrência de março permanece no dia 31. Projetar as duas saídas em março sem recriar a ocorrência de fevereiro.
- Se o emissor informar outro vencimento para a mesma ocorrência, preservar a data confirmada e substituir a previsão, sem gerar baixa automática.
- Com antecipação para sexta, 1º de maio de 2027, sábado, passa para 30 de abril. A ocorrência seguinte permanece em 1º de junho. A mudança de mês não antecipa o reconhecimento de despesa.

### RN-01.02 · Custo médio de moeda estrangeira entre contas próprias

Calcular o custo médio ponderado móvel por conta e moeda. Preservar o histórico de cada aquisição. Para consolidar posições autorizadas da mesma moeda e base de avaliação, dividir a soma dos custos remanescentes pela quantidade total positiva. Contar cada parcela em trânsito uma única vez.

Em [transferências próprias](../../adr/ADR-039.md) na mesma moeda, transportar o custo proporcional pela média da origem, inclusive durante o trânsito. Incorporar o custo à média do destino no recebimento. Registrar encargos separadamente. O principal transferido não realiza ganho ou perda cambial. Conversões entre moedas continuam sujeitas às [regras cambiais](../../adr/ADR-033.md).

A [UX-33](../../ux/33-devolucoes.md) permite confirmar manualmente o crédito integral ou parcial que voltou à origem após débito confirmado, na moeda original e sem nova conversão. Baixar apenas o valor devolvido contra o trânsito na data efetiva. Conciliar o extrato posterior com o crédito existente, sem gerar receita ou repetir o lançamento. Reincorporar o custo proporcional transportado com a parte devolvida. Não recalcular esse custo pela média atual da origem. O restante conserva seu custo em trânsito.

Quando faltar histórico, preservar quantidade e saldo, identificar a base incompleta e não atribuir custo zero. Sinalizar como indisponíveis os resultados que dependam da base ausente. Preservar permissões por recurso, [precisão decimal](../../adr/ADR-037.md) e valores liquidados. O tratamento fiscal permanece fora do escopo.

### Exemplo de verificação

A conta A tem US$ 1.000 adquiridos por R$ 5.000. A conta B tem US$ 1.000 adquiridos por R$ 5.400. Uma transferência de US$ 250 de A para B, sem tarifa, leva R$ 1.250 de custo. Após o recebimento, A retém US$ 750 com custo de R$ 3.750. B passa a US$ 1.250 com custo de R$ 6.650 e média de R$ 5,32 por dólar. A posição conjunta permanece em US$ 2.000 com custo de R$ 10.400 e média de R$ 5,20 por dólar.

### RN-01.03 · Defasagem de cotações na avaliação patrimonial

Admitir até uma publicação cambial diária perdida conforme o calendário do par. Para criptoativos, aceitar preço com até 24 horas entre a referência e o corte da avaliação. Exibir fonte, data e defasagem. Para câmbio, aplicar a tolerância apenas à taxa direta anterior após esgotar as alternativas vigentes. Sem calendário definido, não estender a validade. Se houver preço e câmbio, validar cada um separadamente. Respeitar o instante de conhecimento e o corte da avaliação.

Fora dos limites, manter quantidades e valores nativos disponíveis, destacar os itens sem avaliação e apresentar subtotal parcial ou total indisponível se nada puder ser avaliado. Nunca substituir dados ausentes por zero. A tolerância não se aplica a alertas, confirmações de liquidação ou alterações de valores históricos liquidados.

**Exemplo de verificação.** Se o calendário cambial prevê publicações de segunda a sexta, a taxa de sexta continua vigente até o horário previsto de segunda. Se a publicação de segunda falhar, a taxa de sexta pode ser usada com aviso até o vencimento da publicação de terça. Se esta também faltar, a taxa de sexta perde a elegibilidade.

Um preço de criptoativo de exatamente 24 horas ainda atende ao limite. Com 24 horas e um segundo, manter apenas a quantidade se não houver outro preço elegível. Se o preço for válido e faltar câmbio, preservar o valor na moeda da cotação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0051** — Adicionar testes de domínio antes de integrar a regra ao transporte. Verificar a revisão dos consumidores indicados nas fontes.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [01-nucleo-financeiro](../../business-rules/01-nucleo-financeiro.md) · [REVIEW](../../business-rules/REVIEW.md) · [ADR-016](../../adr/ADR-016.md) · [ADR-020](../../adr/ADR-020.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-026](../../adr/ADR-026.md) · [ADR-028](../../adr/ADR-028.md) · [ADR-033](../../adr/ADR-033.md) · [ADR-034](../../adr/ADR-034.md) · [ADR-036](../../adr/ADR-036.md) · [ADR-037](../../adr/ADR-037.md) · [ADR-039](../../adr/ADR-039.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-044](../../adr/ADR-044.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-048](../../adr/ADR-048.md) · [ADR-054](../../adr/ADR-054.md) · [ADR-055](../../adr/ADR-055.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [FEATURE-02](../../features/FEATURE-02.md) · [FEATURE-07](../../features/FEATURE-07.md) · [FEATURE-08](../../features/FEATURE-08.md) · [33-devolucoes](../../ux/33-devolucoes.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
