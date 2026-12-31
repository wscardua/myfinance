# Bloco 1 — Núcleo financeiro

**Núcleo financeiro · RN-01.01 a RN-01.03 aprovadas** · v1.4 · 31/12/2026 · [Etapa 6](INDEX.md)

## Regras vigentes

A [ARQ-05](../architecture/ARQ-05-financial.md) e o [refinamento funcional](../features/PENDING.md) fundamentam as regras abaixo. O servidor revalida o workspace, os recursos e as permissões, inclusive em tarefas automáticas. Financial calcula os efeitos monetários. A IA requer [prévia e confirmação](../adr/ADR-046.md) para propor mudanças que o usuário queira executar.

| Tema | Regra e efeito observável |
|---|---|
| Contas e saldos | O [livro financeiro](../adr/ADR-016.md) fundamenta os saldos. Uma conta consolidadora soma as [subcontas](../features/FEATURE-02.md) autorizadas e incluídas uma única vez, sem receber lançamentos próprios. |
| Receitas e despesas | Separar [competência e caixa](../adr/ADR-020.md). Permitir lançamento manual sem categoria ou fornecedor. Classificar depois preserva o saldo. Uma baixa parcial reduz o compromisso pelo valor alocado e mantém apenas o residual em aberto. |
| Reservas e saldo livre | Aplicar [D − R − (C − V)](../adr/ADR-041.md) até o corte escolhido. D representa recursos próprios disponíveis, R as reservas ativas, C os compromissos confirmados em aberto até o corte e V a cobertura explícita entre R e C. Excluir crédito e trânsito de D. |
| Transferências | O principal transferido entre contas próprias consolidadas não gera receita ou despesa. Separar encargos. Se a saída anteceder o recebimento, manter [recursos em trânsito](../adr/ADR-039.md) fora do saldo livre. |
| Recorrências | Identificar cada [ocorrência](../adr/ADR-026.md) pela série e posição original. Preservar exceções e liquidações. Nas [despesas variáveis](../features/FEATURE-07.md), usar valor manual ou média das três últimas ocorrências comparáveis liquidadas. A confirmação do compromisso substitui a previsão correspondente. |
| Cartões | Contar limites compartilhados uma vez. A [fatura](../adr/ADR-028.md) inclui parcelas e encargos vinculados. Seu pagamento não reconhece de novo a compra. Simular antecipação não altera a cobrança e antecipar a cobrança não comprova pagamento. |
| Moedas | Balancear por moeda. Preservar valores liquidados. Usar [precisão decimal](../adr/ADR-037.md) e o arredondamento interno aprovado, respeitando exceções documentadas. Se faltar [cotação elegível](../adr/ADR-036.md), identificar a parcela sem conversão. |
| Criptoativos | Controlar [quantidades por ativo](../adr/ADR-055.md), com taxas discriminadas e sem custódia. Variação de preço não gera movimento de caixa. Preço indisponível não equivale a valor zero. |
| Correções | Preservar o lançamento original mediante [reversão vinculada](../adr/ADR-024.md). Se um efeito atingir [período fechado](../adr/ADR-042.md), bloquear a operação inteira. Repetir a [mesma intenção](../adr/ADR-044.md) não duplica efeitos. |

**Exemplo de conferência do saldo livre.** Com R$ 5.000 disponíveis, R$ 1.000 reservados, R$ 1.500 em compromissos e R$ 600 desses compromissos já cobertos pelas reservas, o saldo livre é R$ 3.100. A cobertura evita deduzir os mesmos R$ 600 duas vezes.

## RN-01.01 — Calendário de recorrências

Para [recorrências](../features/FEATURE-07.md) e [contas a pagar e receber](../features/FEATURE-08.md), como gerar previsões quando o dia escolhido não existir no mês ou cair em um fim de semana?

| Opção | Regra proposta | Consequência |
|---|---|---|
| A · Data civil | Usar o último dia do mês quando o dia não existir. Manter sábados e domingos. | Simples de prever, mas obriga a corrigir individualmente séries que mudam nos fins de semana. |
| B · Ajuste por série | Aplicar o mesmo tratamento aos meses curtos e permitir manter a data, antecipar para sexta ou adiar para segunda. Manter a data por padrão. | Acomoda regras diferentes por série. O ajuste pode deslocar a previsão para outro mês. |

### Decisão aprovada · 30/12/2026

**Opção B.** Manter a data por padrão. Para cada série, permitir antecipar sábados e domingos para a sexta-feira anterior ou adiá-los para a segunda-feira seguinte. Calcular cada ocorrência a partir do dia original da série. Se o dia não existir, usar o último dia do mês. Só então aplicar a preferência de fim de semana. Aplicar apenas às previsões geradas, conforme as [datas civis](../adr/ADR-048.md). Preservar ajustes manuais individuais e priorizar o vencimento confirmado pelo emissor. Não presumir feriados, pagamentos ou mudança de competência. Se a data ajustada atravessar o mês, preservar a identidade da ocorrência.

### Exemplos de verificação

- Série mensal no dia 31, mantendo fins de semana. Em 2027, os vencimentos previstos são 31 de janeiro, 28 de fevereiro e 31 de março. Em fevereiro de 2028, usar dia 29.
- Com adiamento para segunda, 28 de fevereiro de 2027 cai em domingo e passa para 1º de março. A ocorrência de março permanece no dia 31. Projetar as duas saídas em março sem recriar a ocorrência de fevereiro.
- Se o emissor informar outro vencimento para a mesma ocorrência, preservar a data confirmada e substituir a previsão, sem gerar baixa automática.
- Com antecipação para sexta, 1º de maio de 2027, sábado, passa para 30 de abril. A ocorrência seguinte permanece em 1º de junho. A mudança de mês não antecipa o reconhecimento de despesa.

## RN-01.02 — Custo médio de moeda estrangeira entre contas próprias

O [ADR-034](../adr/ADR-034.md) definiu a média ponderada móvel para fins gerenciais. A decisão abaixo define o agrupamento das aquisições.

| Opção | Base da média | Consequência |
|---|---|---|
| A · Por moeda no workspace | Reunir as posições na mesma moeda e base de avaliação. | Facilita a visão geral, mas mistura custos de contas diferentes e requer cuidados para que dados privados não influenciem resultados visíveis. |
| B · Por conta e moeda | Calcular a média em cada conta e consolidar os custos das posições autorizadas na mesma base. | Preserva a origem e o isolamento das contas, mas exige transportar o custo junto com a moeda transferida. |

### Decisão aprovada · 30/12/2026

**Opção B.** Calcular o custo médio ponderado móvel por conta e moeda. Preservar o histórico de cada aquisição. Para consolidar posições autorizadas da mesma moeda e base de avaliação, dividir a soma dos custos remanescentes pela quantidade total positiva. Contar cada parcela em trânsito uma única vez.

Em [transferências próprias](../adr/ADR-039.md) na mesma moeda, transportar o custo proporcional pela média da origem, inclusive durante o trânsito. Incorporar o custo à média do destino no recebimento. Registrar encargos separadamente. O principal transferido não realiza ganho ou perda cambial. Conversões entre moedas continuam sujeitas às [regras cambiais](../adr/ADR-033.md).

A [UX-33](../ux/33-devolucoes.md) permite confirmar manualmente o crédito integral ou parcial que voltou à origem após débito confirmado, na moeda original e sem nova conversão. Baixar apenas o valor devolvido contra o trânsito na data efetiva. Conciliar o extrato posterior com o crédito existente, sem gerar receita ou repetir o lançamento. Reincorporar o custo proporcional transportado com a parte devolvida. Não recalcular esse custo pela média atual da origem. O restante conserva seu custo em trânsito.

Quando faltar histórico, preservar quantidade e saldo, identificar a base incompleta e não atribuir custo zero. Sinalizar como indisponíveis os resultados que dependam da base ausente. Preservar permissões por recurso, [precisão decimal](../adr/ADR-037.md) e valores liquidados. O tratamento fiscal permanece fora do escopo.

### Exemplo de verificação

A conta A tem US$ 1.000 adquiridos por R$ 5.000. A conta B tem US$ 1.000 adquiridos por R$ 5.400. Uma transferência de US$ 250 de A para B, sem tarifa, leva R$ 1.250 de custo. Após o recebimento, A retém US$ 750 com custo de R$ 3.750. B passa a US$ 1.250 com custo de R$ 6.650 e média de R$ 5,32 por dólar. A posição conjunta permanece em US$ 2.000 com custo de R$ 10.400 e média de R$ 5,20 por dólar.

## RN-01.03 — Defasagem de cotações na avaliação patrimonial

O [ADR-036](../adr/ADR-036.md) admite a última taxa direta anterior como último recurso dentro de tolerância explícita. O [ADR-054](../adr/ADR-054.md) separa o preço do criptoativo da taxa cambial. A decisão trata da cobertura da avaliação diária quando falta uma atualização.

| Opção | Regra | Consequência |
|---|---|---|
| A · Sem tolerância | Aceitar apenas referências vigentes. | Evita incorporar preços antigos, mas uma coleta perdida pode deixar o patrimônio parcial. |
| B · Tolerância limitada | Permitir a última referência elegível por até uma atualização diária perdida, conforme o calendário do par cambial, e limitar a idade do preço de cripto a 24 horas. | Mantém cobertura durante falhas breves, com risco de diferença em relação ao mercado. |

### Decisão aprovada · 30/12/2026

**Opção B.** Admitir até uma publicação cambial diária perdida conforme o calendário do par. Para criptoativos, aceitar preço com até 24 horas entre a referência e o corte da avaliação. Exibir fonte, data e defasagem. Para câmbio, aplicar a tolerância apenas à taxa direta anterior após esgotar as alternativas vigentes. Sem calendário definido, não estender a validade. Se houver preço e câmbio, validar cada um separadamente. Respeitar o instante de conhecimento e o corte da avaliação.

Fora dos limites, manter quantidades e valores nativos disponíveis, destacar os itens sem avaliação e apresentar subtotal parcial ou total indisponível se nada puder ser avaliado. Nunca substituir dados ausentes por zero. A tolerância não se aplica a alertas, confirmações de liquidação ou alterações de valores históricos liquidados.

**Exemplo de verificação.** Se o calendário cambial prevê publicações de segunda a sexta, a taxa de sexta continua vigente até o horário previsto de segunda. Se a publicação de segunda falhar, a taxa de sexta pode ser usada com aviso até o vencimento da publicação de terça. Se esta também faltar, a taxa de sexta perde a elegibilidade.

Um preço de criptoativo de exatamente 24 horas ainda atende ao limite. Com 24 horas e um segundo, manter apenas a quantidade se não houver outro preço elegível. Se o preço for válido e faltar câmbio, preservar o valor na moeda da cotação.
