# ARQ-05 — Motor financeiro

**Aprovada conceitualmente · ARQ-05.01 a ARQ-05.36** · v1.100 · 31/12/2026 · [Índice](../INDEX.md)

## Revisão de encerramento

A [revisão das 36 questões](ARQ-05-review.md) reúne 43 ADRs. As 29 questões originais têm decisões individuais aprovadas nos [ADRs 013 a 048](../adr/INDEX.md). A questão 05.06 reúne duas decisões e a 05.17 reúne sete. As alternativas e pendências descritas durante a análise registram o contexto de cada escolha. As decisões posteriores complementam as anteriores.

- **Integridade financeira.** Cada efeito monetário é balanceado por moeda e cada efeito de quantidade por ativo. Uma baixa reduz o compromisso sem repetir a despesa. O saldo atual deve ser reconstruível a partir do livro, inclusive após correções e mudanças de fuso.
- **Planejamento e IA.** A cobertura explícita evita deduzir duas vezes um compromisso reservado. Projeções e prévias não alteram o caixa. A confirmação de uma proposta exige autorização atual e execução idempotente.
- **Escopo.** As [questões funcionais 1 e 4](../features/PENDING.md), inicialmente abertas, foram aprovadas em 29/12/2026. As FEATURES 10 e 11 continuam adiadas. Os critérios da [L07](GAPS.md) ainda precisam de verificação no produto.

O proprietário aprovou o encerramento conceitual do conjunto em 26/12/2026. A [ARQ-06](ARQ-06-ai.md) está em análise.

### Extensão de escopo aprovada · FEATURE 32

A [carteira de criptoativos](../features/FEATURE-32.md) foi incluída na V1.0 após as 29 decisões originais. O acompanhamento manual sem custódia e a [identidade dos ativos](../adr/ADR-049.md) foram aprovados. O [ADR-050](../adr/ADR-050.md) define a organização por local de guarda. O [ADR-051](../adr/ADR-051.md) define a precisão por ativo. O [ADR-052](../adr/ADR-052.md) reúne os efeitos de cada negociação. O [ADR-053](../adr/ADR-053.md) trata das transferências e taxas. O [ADR-054](../adr/ADR-054.md) define as cotações manuais e a avaliação. O [ADR-087](../adr/ADR-087.md) acrescenta preços automáticos. O [ADR-055](../adr/ADR-055.md) vincula partidas auxiliares de quantidade aos efeitos monetários e define a consolidação. A [integração futura de investimentos](../adr/ADR-047.md) continua adiada.

## ARQ-05.01 — Como registrar os efeitos de uma operação?

A decisão é interna ao domínio Financial. Nos dois modelos, a interface pode oferecer ações como “Registrar compra” e “Pagar fatura”. O servidor valida os efeitos em uma transação atômica. Permanecem válidos os [tipos monetários da ARQ-03](ARQ-03-grpc.md), a [persistência da ARQ-04](ARQ-04-data.md) e a [REV-08](REVIEW.md).

| Critério | A · Movimentos tipados | B · Partidas dobradas internas |
|---|---|---|
| Representação | Tipo de operação, valores, contas afetadas e vínculos específicos | Operação de negócio traduzida em duas ou mais partidas com débitos e créditos |
| Validação | Regras próprias por tipo e vínculos entre movimentos | Regras por tipo mais igualdade entre débitos e créditos na mesma base monetária |
| Transferência | Vincular saída e entrada, excluir o principal dos totais de consumo | Movimentar duas contas de ativo e separar a despesa de tarifa |
| Cartão | Controlar a obrigação e distinguir pagamento de compra nas consultas | Compra aumenta a obrigação. Pagamento reduz a obrigação e o ativo |
| Esforço | Menor desenho inicial, mais caminhos de validação à medida que surgem operações compostas | Exige contas internas, mapeamento de operações e testes de classificação desde o começo |
| Correção | Verificar os efeitos vinculados conforme cada tipo | Uma inversão balanceada pode compensar efeitos. A política de correção ainda será decidida |

### Caso 1 · Compra de R$ 300 e pagamento parcial de R$ 120

Hipótese ilustrativa para a [FEATURE 09](../features/FEATURE-09.md) com compra reconhecida integralmente, sem juros, sem saldo anterior no cartão e sem outras operações. O momento de reconhecimento definitivo pertence à questão 7.

No modelo A, associar a compra à fatura e registrar o pagamento como baixa vinculada. O relatório de despesas deve excluir essa baixa e o fluxo da conta deve incluí-la.

No modelo B, uma possibilidade de representação é a seguinte.

| Operação | Débito | Crédito | Valor |
|---|---|---|---:|
| Compra | Despesa de alimentação | Obrigação do cartão | R$ 300 |
| Pagamento | Obrigação do cartão | Conta bancária | R$ 120 |

Os dois modelos devem resultar em R$ 300 de despesa reconhecida, R$ 120 de saída bancária e R$ 180 em aberto. Reenviar a confirmação com a mesma chave preserva os três resultados. Uma segunda baixa legítima de igual valor precisa de identificação própria.

### Caso 2 · Transferência de R$ 500 com tarifa adicional de R$ 5

Na [FEATURE 04](../features/FEATURE-04.md), ambas as contas próprias integram a consolidação. No modelo A, relacionar a saída do principal à entrada e associar a tarifa ao mesmo fato. No modelo B, debitar R$ 500 no destino e R$ 5 em despesa de tarifa e creditar R$ 505 na origem. Nos dois, o saldo consolidado cai R$ 5 e a receita é zero.

Uma falha que retire a tarifa sem ajustar o crédito deixa R$ 500 em débitos contra R$ 505 em créditos. O balanceamento detecta a diferença. Se a tarifa for classificada como alimentação, os valores continuam balanceados. O domínio ainda precisa verificar a classificação e reconciliar os totais com a origem.

### Limites da decisão

- Uma operação duplicada também pode estar balanceada. Idempotência, autorização, concorrência e conciliação são controles independentes.
- Na [FEATURE 29](../features/FEATURE-29.md), somar BRL e USD diretamente seria inválido. A questão 17 deverá comparar balanceamento por moeda com contas de conversão e balanceamento em base comum com valores originais preservados. A questão 18 tratará dos resíduos de arredondamento.
- A escolha não define o esquema físico, a fonte dos saldos, a imutabilidade, o regime de reconhecimento ou a contabilização de previsões. Simulações permanecem isoladas dos fatos reais.

### Decisão aprovada · [ADR-013](../adr/ADR-013.md)

**Questão 1 — Adotar B, partidas dobradas internas, com ações de negócio simples na interface.** A combinação de cartões, transferências, tarifas e liquidações parciais já exige efeitos coordenados na V1.0. A validação comum justifica o custo de mapear as operações. O modelo A continua viável com verificações equivalentes por tipo.

## ARQ-05.02 — Como organizar o ledger financeiro?

O ledger é o livro de lançamentos que reúne as partidas geradas pelas operações. A questão é onde aplicar as regras comuns e como rastrear efeitos que envolvem mais de um produto financeiro.

| Alternativa | Benefício | Custo ou risco |
|---|---|---|
| A · Livros especializados por produto, como contas e cartões | Cada produto pode evoluir seu registro de forma independente. | Operações entre livros exigem vínculos, regras de contrapartida e reconciliação entre os registros. |
| B · Livro lógico único por workspace no domínio Financial | Um conjunto de regras valida as partidas de todos os produtos. O extrato pode rastrear a operação de origem. | Exige um contrato comum de registro e cuidado para preservar permissões por recurso. |

### Exemplo · Pagamento de fatura

Na baixa de R$ 120 do caso anterior, a fatura mantém o vínculo com a compra e o pagamento. Com B, o motor grava em conjunto o débito na obrigação do cartão e o crédito na conta bancária. Cada extrato consulta o efeito que lhe corresponde. Se o extrato bancário importado confirmar a mesma baixa, a conciliação deve associá-lo ao registro existente. Uma correspondência ambígua segue para revisão.

### Decisão aprovada · [ADR-014](../adr/ADR-014.md)

**Opção B.** Contas, cartões e transferências compartilham o mesmo livro lógico dentro de cada workspace. Os módulos preservam seus dados específicos, como fechamento e vencimento de fatura. O acesso a uma conta não concede acesso automático aos dados da contrapartida.

A decisão mantém o PostgreSQL compartilhado da [ARQ-04](ARQ-04-data.md) e a [REV-04](REVIEW.md). O isolamento é lógico, sem criar banco ou schema por workspace. A estrutura das partidas, a fonte dos saldos, a materialização e a imutabilidade seguem para as questões 3, 4, 5 e 24.

## ARQ-05.03 — Como relacionar operações de negócio e partidas?

A decisão trata do modelo conceitual. Os dois desenhos mantêm o ledger unificado e validam o balanceamento de cada lançamento.

| Opção | Estrutura | Consequência |
|---|---|---|
| A · Dois níveis | Uma transação reúne os dados de negócio e um conjunto balanceado de duas ou mais partidas. | Menos entidades. Para reunir fatos em datas distintas, é preciso relacionar transações ou usar o registro de origem do produto. |
| B · Três níveis | Uma operação agrupa lançamentos contábeis. Cada lançamento reúne duas ou mais partidas e se equilibra de forma independente. | Uma única referência permite rastrear efeitos em datas diferentes. O custo é manter a identidade da operação e evitar duplicação de dados entre os níveis. |

### Exemplo · Despesa com duas baixas

Hipótese de reconhecimento por competência, sem juros, apenas para comparar as estruturas. A questão 7 confirmou a integração entre competência e caixa. Uma despesa de R$ 300 gera uma obrigação paga em dois momentos, conforme as [FEATURE 03](../features/FEATURE-03.md) e [FEATURE 08](../features/FEATURE-08.md).

| Lançamento | Débito | Crédito | Valor |
|---|---|---|---:|
| Reconhecimento | Despesa | Obrigação a pagar | R$ 300 |
| Primeira baixa | Obrigação a pagar | Conta bancária | R$ 120 |
| Segunda baixa | Obrigação a pagar | Conta bancária | R$ 180 |

Com A, três transações podem apontar para o mesmo compromisso. Com B, uma operação reúne os três lançamentos e suas seis partidas. Depois da primeira baixa restam R$ 180 em aberto. A segunda zera a obrigação. A despesa total permanece em R$ 300.

### Decisão aprovada · [ADR-015](../adr/ADR-015.md)

Estrutura conceitual aprovada — `FinancialOperation → JournalEntry → Posting`.

**Opção B.** Usar a operação como referência comum para rastrear o ciclo financeiro entre produtos. Cada fato reconhecido gera um lançamento atômico com suas partidas. Uma operação ainda sem efeito reconhecido pode ter zero lançamentos. Cada baixa possui identificação própria para que repetir uma confirmação não duplique seu efeito.

Uma transferência de R$ 500 com tarifa de R$ 5 cobrada no mesmo ato pode gerar um único lançamento com três partidas. A existência de três níveis não exige separar cada componente em um lançamento distinto.

A operação financeira referencia os dados específicos de origem sem replicar o cadastro da fatura ou do compromisso. A [MD-04](../data-model/04-lancamentos.md) exige validação pelo motor Financial e conferência diferida no PostgreSQL antes da confirmação. Cada lançamento monetário deve ter pelo menos duas partidas e equilibrar débitos e créditos por moeda. Uma falha reverte toda a transação, inclusive as atualizações dos [saldos atuais](../adr/ADR-017.md).

## ARQ-05.04 — Qual é a fonte oficial do saldo registrado de uma conta?

A decisão define qual registro interno prevalece diante de uma divergência para o mesmo workspace, conta, moeda e instante de corte. A forma de servir consultas pertence à ARQ-05.05.

| Opção | Autoridade | Consequência |
|---|---|---|
| A · Saldo persistido na conta | O valor mantido na conta prevalece. Cada alteração deve atualizar o saldo e o ledger atomicamente. | A leitura corrente é direta. Se o histórico divergir, a reconstrução pelas partidas sozinha não garante recuperar o valor considerado oficial. |
| B · Partidas do ledger | O saldo resulta das partidas dos lançamentos válidos para o corte, incluindo a abertura. | Cada variação pode ser explicada pelo histórico. Qualquer saldo armazenado para leitura deve ser reconstruível e ter seu corte identificado. |

### Exemplo · Divergência interna e conciliação externa

A [UX-05](../ux/05-saldo-inicial.md) mostra na mesma tela o saldo antes da primeira movimentação da data escolhida. A abertura compõe o saldo sem gerar receita ou despesa. Ao mudar a data, solicitar o valor correspondente e renovar a prévia. Adiar mantém a abertura pendente. Aplicar o corte por data civil da conta, sem excluir movimentos do próprio dia. Ver [MD-05](../data-model/05-contas.md).

Uma conta bancária de ativo em BRL tem abertura de R$ 1.000, entrada de R$ 500 e saída de R$ 120. Na opção B, os débitos aumentam esse ativo e os créditos o reduzem. O saldo registrado é R$ 1.380. A abertura participa do saldo sem gerar receita.

- Se uma visão interna indicar R$ 1.500, conferir primeiro o corte e os filtros. Confirmada a inconsistência da visão, reconstruí-la a partir das partidas. Criar outra saída de R$ 120 duplicaria o efeito.
- Se o banco informar R$ 1.370, investigar a diferença de R$ 10 na [conciliação](../features/FEATURE-18.md). Uma tarifa ausente é uma hipótese. Só registrar um novo fato após validar sua origem e descartar duplicidade.

### Decisão aprovada · [ADR-016](../adr/ADR-016.md)

**Opção B.** Usar o ledger como referência interna do saldo registrado. A aplicação pode manter visões derivadas para consulta. Um valor importado é evidência para conciliação. A existência de uma operação sem partidas, de uma previsão ou de uma simulação não altera o saldo registrado.

Ficam abertas a materialização (05.05), a consulta histórica (05.06), as datas e estados elegíveis (05.07 a 05.09), as correções (05.11), o câmbio (05.17) e a distinção entre saldo livre e comprometido (05.22).

## ARQ-05.05 — Como consultar o saldo atual?

O [ADR-016](../adr/ADR-016.md) define a autoridade das partidas. Esta questão define o caminho de leitura para contas e dashboard.

| Opção | Leitura e atualização | Custo ou risco |
|---|---|---|
| A · Cálculo sob demanda | Agregar as partidas elegíveis no PostgreSQL, agrupadas por conta autorizada e moeda. | Simplifica a escrita. O trabalho de leitura cresce com as partidas abrangidas pelo corte. |
| B · Saldo materializado síncrono | Atualizar o saldo derivado de cada conta afetada na mesma transação das partidas. | Leitura direta. Exige controlar concorrência, reprocessamento e reconstrução, especialmente em importações e transferências. |
| C · Saldo materializado assíncrono | Consumir eventos após o commit e identificar o corte processado. | Pode exibir valor anterior após uma operação. Exige deduplicação, detecção de atraso e leitura direta do ledger quando a atualização imediata for necessária. |

### Decisão aprovada · [ADR-017](../adr/ADR-017.md)

**Opção B desde a V1.0.** Atualizar os saldos atuais afetados na mesma transação PostgreSQL das partidas. Aguardar o commit para confirmar a operação. Se uma atualização falhar, reverter o conjunto. O ledger continua sendo a fonte oficial para conferência e reconstrução.

A [MD-05](../data-model/05-contas.md) separa contas financeiras (financial.accounts), contas contábeis (financial.ledger_accounts) e saldos atuais (financial.current_balances). Cada conta independente ou subconta tem uma conta contábil de saldo por moeda habilitada. Agrupadoras não recebem partidas nem têm saldo próprio.

### Critérios propostos

Centralizar no domínio Financial a consulta dos saldos registrados. Consultar em lote as contas autorizadas e preservar os totais separados por moeda. Uma conta sem partidas elegíveis deve aparecer com saldo zero. A consolidação cambial pertence à questão 05.17.

Como critério proposto, após confirmar uma transferência, uma nova consulta ao banco primário deve refletir origem e destino no mesmo corte. Para uma transferência de R$ 500 com tarifa de R$ 5, a variação da origem é de −R$ 505 e a do destino é de +R$ 500. A opção C precisaria verificar se ambos os efeitos já estão disponíveis antes de servir essa leitura.

Monitorar latência P95 de leitura e escrita, CPU, vazão de importações e espera por bloqueios. Reavaliar as alternativas caso sejam identificados gargalos. Os limites serão definidos na ARQ-12. Nenhum benchmark foi executado.

A consulta histórica continua na questão 05.06. A estratégia de leitura não substitui o controle transacional de concorrência da questão 05.25.

## ARQ-05.06 — Como consultar o saldo histórico?

O [ADR-017](../adr/ADR-017.md) cobre o saldo atual. Para uma data passada, distinguir o saldo reconstituído com os fatos válidos conhecidos hoje do saldo que era conhecido pelo sistema naquela data.

### Exemplo de lançamento retroativo

Em 10/12, uma conta apresentava R$ 1.000. Em 12/12, uma tarifa de R$ 20 é registrada com efeito em 09/12, supondo que a política de retroatividade permita. O saldo de 10/12 recalculado passa a R$ 980. O valor conhecido em 10/12 continua sendo R$ 1.000. Reproduzir essa segunda perspectiva exige preservar o histórico de registros e correções com seus instantes de conhecimento.

### ARQ-05.06.1 — Estratégia de cálculo histórico

| Opção | Estratégia para reconstituir o saldo | Consequência |
|---|---|---|
| A · Ledger sob demanda | Agregar partidas válidas até o corte. Para gráficos, calcular o saldo de abertura e acumular as variações por dia em lote. | Dispensa manutenção de cópias históricas. O custo cresce com o histórico consultado. |
| B · Snapshots periódicos | Partir do último saldo de referência válido até o corte e aplicar as partidas posteriores até a data consultada. | Reduz o intervalo de cálculo quando há referência válida. Correções retroativas exigem invalidar ou reconstruir os snapshots afetados. |
| C · Saldos diários persistidos | Manter o saldo de cada dia por conta e moeda. | Facilita a leitura de séries longas. Uma alteração retroativa pode exigir atualizar muitos dias. |

#### Decisão aprovada · [ADR-018](../adr/ADR-018.md)

**Opção A para o histórico inicial.** Servir o saldo reconstituído por data de efeito. Manter a leitura síncrona materializada do saldo atual. Para o mesmo corte, escopo e conjunto de partidas, as duas consultas devem concordar. Avaliar B se consultas históricas apresentarem gargalos.

### ARQ-05.06.2 — Rastreabilidade temporal

**Opção B aprovada** · [ADR-019](../adr/ADR-019.md)

- **A** — Reconstruir somente o saldo histórico com os fatos válidos conhecidos hoje. No exemplo, a consulta de 10/12 retorna R$ 980 após a correção.
- **B** — Preservar também a capacidade de reproduzir o saldo conhecido em um instante passado. No exemplo, consultar 10/12 com o conhecimento de 10/12 retorna R$ 1.000.

A opção B permite investigar os valores que fundamentaram análises anteriores. Isso exige preservar a sequência temporal de inclusões e correções. Snapshots recalculáveis, por si sós, não preservam versões anteriores. As questões 05.08, 05.10, 05.11 e 05.24 detalharão datas, retroatividade, correções e imutabilidade. A política de fechamento continua na 05.23.

## ARQ-05.07 — Como apresentar caixa e competência?

O fluxo de caixa realizado acompanha entradas e saídas efetivas. O resultado por competência atribui receitas e despesas ao período do fato econômico. A data de vencimento orienta compromissos e previsões.

| Opção | Critério | Consequência |
|---|---|---|
| A · Caixa como único critério de resultado | Atribuir receitas e despesas às liquidações correspondentes. | Facilita comparar com pagamentos, mas desloca o consumo para os períodos de pagamento. |
| B · Competência e caixa sobre o mesmo ledger | Reconhecer o fato econômico por competência e acompanhar as liquidações no fluxo de caixa. | Explica diferenças entre consumo e desembolso. Exige identificar o critério de cada indicador e vincular baixas aos fatos de origem. |

### Exemplo ilustrativo · Serviço prestado ao usuário em dezembro

Um serviço integralmente consumido em dezembro custa R$ 900. O usuário paga R$ 300 em janeiro e R$ 600 em fevereiro, sem encargos. Na opção B, os efeitos incrementais são os seguintes.

| Período | Despesa por competência | Saída de caixa | Obrigação ao final |
|---|---:|---:|---:|
| Dezembro | R$ 900 | R$ 0 | R$ 900 |
| Janeiro | R$ 0 | R$ 300 | R$ 600 |
| Fevereiro | R$ 0 | R$ 600 | R$ 0 |

### Decisão aprovada · [ADR-020](../adr/ADR-020.md)

**Opção B.** Reconhecer uma única despesa e vincular as duas baixas à obrigação. O dashboard deve distinguir resultado e caixa. O pagamento de uma fatura reduz a obrigação e o caixa sem duplicar despesas já reconhecidas nas compras. Transferências entre contas próprias incluídas no mesmo consolidado têm efeito líquido zero sobre o caixa pelo principal.

A decisão mantém o [ledger unificado](../adr/ADR-014.md) e a [estrutura de três níveis](../adr/ADR-015.md). As questões 05.08 e 05.14 a 05.16 detalham datas, parcelamentos, cartões e pagamentos parciais. O [ADR-045](../adr/ADR-045.md) aplica essas regras ao planejamento.

## ARQ-05.08 — Qual data determina o efeito de cada lançamento?

A [ARQ-03](ARQ-03-grpc.md) e a [ARQ-04](ARQ-04-data.md) já separam datas civis (`DATE`) de instantes (`TIMESTAMPTZ`). O [ADR-019](../adr/ADR-019.md) exige preservar quando cada versão passou a ser conhecida pelo sistema. A escolha abaixo trata de como determinar a data de efeito no ledger.

| Opção | Como obter a data de efeito | Consequência |
|---|---|---|
| A · Derivar na consulta | Aplicar as regras às datas da versão de origem válida no corte de conhecimento solicitado. | Evita armazenar um valor derivado. A reconstrução exige recuperar também as regras históricas de cada produto. |
| B · Fixar por lançamento | O motor determina a data de efeito ao registrar cada JournalEntry e aplica o mesmo dia a todas as suas partidas. | Simplifica os cortes históricos. Exige validar a data contra a origem e preservar os efeitos anteriores em correções. |

### Papéis das datas

| Informação | Significado aprovado |
|---|---|
| Operação | Dia civil do fato de origem, como a contratação de um serviço. |
| Competência | Período econômico de atribuição da receita ou despesa. A regra de reconhecimento define o dia de efeito dentro desse período. |
| Vencimento | Prazo do compromisso ou parcela. Isoladamente, não gera baixa. |
| Liquidação | Dia em que cada pagamento ou recebimento se efetivou. Determina o efeito da baixa sobre o caixa. |
| Efeito do lançamento | Dia em que as partidas do lançamento afetam as respectivas contas. |
| Registro e conhecimento | O registro identifica quando o sistema gravou um dado. O corte de conhecimento usa o instante em que a versão passou a integrar o histórico financeiro. Um rascunho pode ser salvo antes da confirmação. |

### Exemplo · Pagamento informado com atraso

O serviço de R$ 900 do exemplo anterior foi contratado em 15/12/2026, concluído e reconhecido em 20/12/2026, com vencimento em 15/01/2027. A baixa parcial de R$ 300 ocorreu em 08/01/2027 e foi registrada e confirmada em 12/01/2027. Os R$ 600 restantes foram pagos em fevereiro. O exemplo desconsidera encargos.

Ao consultar 10/01 com o conhecimento disponível naquele dia, o sistema ainda mostra R$ 900 em aberto. Após 12/01, a reconstrução de 10/01 inclui a saída de R$ 300 e mostra R$ 600 em aberto. A competência permanece em dezembro.

### Decisão aprovada · [ADR-021](../adr/ADR-021.md)

**Opção B.** O motor determina a data de efeito de cada lançamento a partir do fato que ele representa. A interface solicita apenas os dados necessários à operação. A decisão não exige um campo editável adicional para o usuário.

Estados, correções retroativas, parcelamentos, períodos bloqueados e fusos estão detalhados nas questões 05.09, 05.10, 05.14, 05.23 e 05.29.

## ARQ-05.09 — Como representar os estados de uma operação?

A [FEATURE 08](../features/FEATURE-08.md) permite baixas parciais e a [FEATURE 18](../features/FEATURE-18.md) permite conciliar cada movimento. Uma obrigação pode continuar em atraso depois de uma baixa conciliada.

| Alternativa | Funcionamento | Consequência |
|---|---|---|
| A · Estado único por operação | Um código resume o estado principal ou combina todas as condições. | Facilita fluxos simples. Para representar condições simultâneas, exige definir prioridades que ocultam informação ou multiplicar os códigos. |
| B · Estados por responsabilidade | Separar o ciclo da operação, a liquidação do compromisso, a situação do vencimento, a conciliação de cada movimento e a reversão dos lançamentos. | Preserva condições simultâneas. Exige validar as relações entre os estados e definir como apresentá-los em conjunto. |

### Exemplo · Posição em 20/01/2027

No exemplo anterior, suponha que a saída de R$ 300 tenha sido conciliada em 18/01. Na consulta de 20/01 com os fatos conhecidos até esse dia, a despesa de R$ 900 está reconhecida, a obrigação está parcialmente liquidada e R$ 600 estão em atraso desde o dia seguinte ao vencimento de 15/01. A conciliação confirma a baixa de R$ 300 sem criar outra saída nem quitar a obrigação.

### Decisão aprovada · [ADR-022](../adr/ADR-022.md)

**Opção B.** Registrar as decisões de negócio e os vínculos de conciliação. Derivar o grau de liquidação dos valores válidos e o atraso do vencimento e do valor em aberto no corte consultado, respeitando o [ADR-019](../adr/ADR-019.md). Derivar a reversão dos estornos vinculados aos lançamentos originais. Exibir um resumo simples e permitir consultar as baixas individuais.

Uma previsão isolada não gera partidas. Cancelar uma previsão sem efeitos no ledger é distinto de reverter um efeito já reconhecido. Se uma baixa for revertida, recalcular o valor em aberto e reavaliar o vínculo de conciliação. Os códigos e as transições detalhadas permanecem em aberto, assim como as regras específicas de estorno, conciliação e pagamento parcial das questões 05.11, 05.12 e 05.16.

## ARQ-05.10 — Como incorporar operações retroativas?

O [ADR-021](../adr/ADR-021.md) distingue a data de efeito do momento de registro. A decisão trata da inclusão tardia de fatos em períodos permitidos. Correções de registros existentes e bloqueios de períodos ficam nas questões 05.11 e 05.23.

| Alternativa | Tratamento | Consequência |
|---|---|---|
| A · Registro tardio com atualização imediata de todos os derivados determinísticos | Aguardar também o recálculo de indicadores, orçamentos e projeções afetados antes de concluir a solicitação. | Reduz a defasagem na entrega, mas aumenta a latência e o custo das importações. Uma falha posterior ao commit exige distinguir gravação concluída de atualização pendente. |
| B · Registro tardio com atualização seletiva em segundo plano | Confirmar o núcleo financeiro atomicamente e processar os derivados afetados pela fila já aprovada. | Mantém o saldo atual consistente e exige controlar a defasagem dos derivados, as tentativas e a ordem das atualizações. |

### Exemplo · Tarifa de janeiro informada em fevereiro

Uma conta em BRL tinha R$ 1.000 no encerramento de janeiro e recebeu R$ 500 em fevereiro. Em 05/02, o usuário confirma uma tarifa ainda ausente de R$ 20 com efeito em 28/01. Admitindo período aberto e nenhuma outra movimentação, o saldo atual passa de R$ 1.500 para R$ 1.480. O encerramento de janeiro recalculado fica em R$ 980. A posição conhecida em 31/01 permanece em R$ 1.000.

### Decisão aprovada · [ADR-023](../adr/ADR-023.md)

Na [UX-22](../ux/22-saude-financeira.md), abrir os detalhes pela composição das seis dimensões, com período, método, notas, pesos, contribuições e lacunas. Manter acesso aos critérios e à evolução em tabela acessível, separando períodos não comparáveis. A apresentação independe da IA.

A [MD-17](../data-model/17-indicadores.md) prevê resumos diários reconstruíveis de receitas e despesas por recurso, moeda, categoria e regime. Revalidar o acesso antes de exibir cada resultado. Se o resumo incluir dados sem autorização, consultar apenas os fatos autorizados na origem.

**Opção B.** Validar autorização, período, origem e duplicidade. Aplicar a data de efeito real e preservar o instante de conhecimento. Gravar partidas, variação dos [saldos atuais](../adr/ADR-017.md) e evento de outbox na mesma transação. A [consulta histórica](../adr/ADR-018.md) continua sob demanda. Respeitar os valores e taxas das liquidações históricas.

Identificar os derivados afetados por conta, moeda, categoria, período e dependências. Consolidar os impactos de importações em lote. Comparar a versão de origem com a versão processada para sinalizar defasagem desde o commit. Evitar que uma tarefa antiga sobrescreva um resultado mais recente. Reprocessar de forma idempotente, sem duplicar a operação em caso de falha. Preservar análises anteriores com seus cortes de conhecimento e versões. Reavaliar recomendações afetadas conforme a relevância, sem disparar uma nova inferência para cada lançamento.

## ARQ-05.11 — Como corrigir registros e representar estornos?

A escolha trata dos efeitos já contabilizados. Rascunhos sem partidas podem ser editados diretamente. Uma alteração puramente descritiva deve manter histórico auditável. Se a mudança alterar conta, valor, moeda ou data de efeito, ela afeta o ledger.

| Alternativa | Correção de erro de registro | Consequência |
|---|---|---|
| A · Versões do lançamento | Preservar a versão anterior e registrar a substituta. Para cada corte de conhecimento, considerar somente a versão aplicável. | Menos partidas de compensação. Consultas e conciliações precisam resolver a versão válida. |
| B · Reversão vinculada e substituição | Manter o lançamento original, neutralizar seus efeitos com partidas inversas e registrar o lançamento correto, quando aplicável. | Permite reconstruir o saldo pela soma das partidas. Exige agrupar a cadeia e excluir correções técnicas dos totais brutos de entradas e saídas reais. |

### Dois fatos com o mesmo efeito líquido

Uma compra à vista foi registrada por R$ 500 em 10/01. Em 05/02, surge uma diferença de R$ 50. Os exemplos pressupõem períodos autorizados e ausência de encargos.

| Situação | Tratamento aprovado em B | Efeito no caixa de janeiro | Efeito no caixa de fevereiro |
|---|---|---:|---:|
| O comprovante confirma que a compra sempre foi de R$ 450 | Reverter os R$ 500 e registrar R$ 450 com efeito em 10/01 e conhecimento em 05/02. | −R$ 450 | R$ 0 |
| A compra foi de R$ 500 e a loja devolveu R$ 50 em 05/02 | Vincular o reembolso parcial à compra com efeito na data real do crédito. | −R$ 500 | +R$ 50 |

Nos dois casos, o caixa acumulado varia em −R$ 450. A consulta com conhecimento até 31/01 preserva a saída então conhecida de R$ 500. O reembolso real é um novo fato também na opção A.

### Decisão aprovada · [ADR-024](../adr/ADR-024.md)

**Opção B.** Vincular original, reversão e eventual substituição com motivo, autor e instante de conhecimento. Registrar a correção, os saldos afetados e o evento de outbox atomicamente, aplicando o [ADR-023](../adr/ADR-023.md). Uma duplicata confirmada pode exigir apenas reversão. Não gerar receita fictícia pela compensação técnica.

Suportar estornos totais, parciais e múltiplos. Validar o valor ainda reversível e a idempotência. Reavaliar baixas e conciliações afetadas sem duplicar fluxos externos. Preservar a consulta detalhada para auditoria e apresentar a operação corrigida de forma agrupada. Aplicar o [fechamento por conta](../adr/ADR-042.md) e a [política de exclusão](../adr/ADR-043.md).

A [questão funcional 11](../features/PENDING.md), aprovada em 30/12/2026, permite reversão integral ou seletiva de lotes importados. Preservar operações preexistentes e revalidar as dependências da seleção confirmada antes de aplicar os efeitos.

## ARQ-05.12 — Como conciliar evidências externas com movimentos internos?

A [FEATURE 17](../features/FEATURE-17.md) preserva a origem das linhas importadas. A [FEATURE 18](../features/FEATURE-18.md) compara essas evidências aos movimentos da conta, respeitando as permissões e a granularidade do [ADR-022](../adr/ADR-022.md).

| Alternativa | Vínculo | Consequência |
|---|---|---|
| A · Um para um | Cada linha corresponde a um movimento interno. | Validação simples. Pagamentos agrupados ou fracionados ficam pendentes para tratamento excepcional. |
| B · Alocação por valor | Cada vínculo identifica a linha, o movimento e a parcela conciliada. Vários vínculos permitem composições 1:1, 1:N, N:1 e N:M. | Preserva os registros originais e identifica o residual. Exige impedir alocações concorrentes acima do valor disponível em ambos os lados. |

### Exemplo · Débito agrupado

Um débito bancário de R$ 900 liquida dois pagamentos de R$ 300 e R$ 600 já registrados na mesma conta. Com B, alocar R$ 300 ao primeiro e R$ 600 ao segundo. Após o primeiro vínculo, a linha ainda tem R$ 600 a conciliar. Após o segundo, o residual é zero. A soma coincidente não prova a correspondência. O saldo permanece igual nos dois passos.

### Decisão aprovada · [ADR-025](../adr/ADR-025.md)

**Opção B.** Permitir todas as cardinalidades pelo mesmo mecanismo, começando a automação por correspondências 1:1 inequívocas. Validar workspace, conta, moeda, direção, valor disponível e identidade da origem. Exigir identificador externo estável e correspondente no movimento para o vínculo automático inicial. Submeter agrupamentos, diferenças e candidatos ambíguos à revisão. Similaridade de data, valor e descrição serve para ordenar sugestões.

A [UX-07](../ux/07-conciliacao.md) apresenta os motivos, os valores e o que restaria para conciliar de cada lado. Comparar alternativas sem pré-seleção quando houver ambiguidade. Oferecer seleção manual mesmo sem sugestão. Exigir revisão e confirmação explícita do grupo.

A [PB-08](../contracts/08-conciliacao.md) confirma em uma única transação as alocações de cada grupo revisado. Um conflito impede a gravação do grupo inteiro. Desfazer um vínculo libera apenas o valor correspondente nos dois lados e preserva o saldo bancário.

Tratar separadamente reimportação, conciliação e lançamento ausente. Reprocessar a mesma evidência identificada deve preservar os vínculos sem duplicá-los. Linhas idênticas sem identificação confiável podem representar compras distintas. Se só existir uma previsão, propor a baixa para confirmação e vincular a evidência ao movimento efetivo. Para transferências próprias, conciliar cada ponta na conta correspondente. Desfazer um vínculo exige histórico e libera o valor alocado. Uma correção financeira segue o [ADR-024](../adr/ADR-024.md).

## ARQ-05.13 — Quando gerar os compromissos recorrentes?

A [FEATURE 07](../features/FEATURE-07.md) abrange receitas e despesas fixas ou estimadas. A regra define frequência e vigência. Cada ocorrência representa um compromisso previsto. Somente fatos reconhecidos produzem partidas no ledger.

| Alternativa | Funcionamento | Consequência |
|---|---|---|
| A · Geração sob demanda | Calcular as datas da série ao consultar um período. Persistir exceções e ocorrências que recebam uma ação. | Poucas gravações antecipadas. Consultas, lembretes e importações precisam resolver a mesma regra e as mesmas exceções. |
| B · Janela móvel | Persistir as ocorrências próximas e estender o horizonte periodicamente. Projetar as mais distantes sob demanda. | Facilita lembretes, edições e vínculos com extratos. Exige reposição idempotente da janela e tratamento das mudanças de série. |

### Exemplo · Mudança de mensalidade

Uma assinatura de R$ 100 por mês foi paga e conciliada em janeiro. Fevereiro tem desconto individual confirmado para R$ 80. A mensalidade padrão aumenta para R$ 120 a partir de fevereiro. Na opção B, a prévia mantém janeiro em R$ 100, destaca a exceção de fevereiro em R$ 80 e aplica R$ 120 a março e aos meses seguintes. Substituir a exceção exige escolha explícita.

### Decisão aprovada · [ADR-026](../adr/ADR-026.md)

**Opção B.** O domínio Financial versiona a regra a partir da ocorrência escolhida. Automation agenda a reposição da janela. Planning usa a mesma regra e as exceções para projetar períodos além dela. A extensão da janela permanece configurável, sem prazo fixado nesta etapa.

- A [UX-35](../ux/35-criacao-recorrencias.md) permite criar a série com ou sem vínculos históricos. Mostrar candidatos autorizados sem seleção automática e exigir confirmação. Associar cada lançamento a uma única ocorrência. Preservar fatos e períodos fechados, sem gerar pendências retroativas para lacunas.
- Aplicar o [calendário da RN-01.01](../business-rules/01-nucleo-financeiro.md) às previsões, mantendo o dia original da série nos períodos seguintes.
- Identificar cada ocorrência pela série e posição lógica original, preservando a identidade ao editar o vencimento. Reexecutar a geração deve manter uma única ocorrência por posição e respeitar cancelamentos individuais.
- Oferecer edição individual ou desta ocorrência em diante. Preservar fatos contabilizados e vínculos. Sinalizar conflitos com exceções, pagamentos parciais ou mudanças de frequência para revisão.
- Conforme a [PB-27](../contracts/27-recorrencias.md), limitar a mudança de valor fixo ao intervalo entre a posição escolhida, inclusive, e a próxima versão programada, exclusive. Aplicar esse limite na janela e na projeção complementar.
- Na [UX-10](../ux/10-recorrencias.md), selecionar a primeira ocorrência suspensa e a primeira de retorno. Mostrar o intervalo afetado e retomar pela regra vigente, preservando reajustes e exceções. Encerrar exige escolha explícita e não prevê retorno. Nenhuma ação cancela contratos externos.
- Suspender a geração no intervalo indicado ou encerrar a série a partir do corte escolhido. Excluir da projeção as previsões simples atingidas, preservando o histórico e submetendo compromissos já assumidos a revisão.
- Para cada posição, priorizar a ocorrência existente sobre a projeção virtual. Considerar apenas o residual previsto após uma baixa parcial. Aplicar a [conciliação aprovada](../adr/ADR-025.md) para evitar registrar novamente pagamentos importados.
- Para despesas variáveis, aplicar o [método escolhido por série](../features/PENDING.md). No modo histórico, recalcular a média com as três últimas ocorrências autorizadas, comparáveis e integralmente liquidadas na mesma moeda. Preservar ajustes individuais e fatos confirmados.
- Usar padrões históricos para sugerir assinaturas e recorrências. Solicitar confirmação antes de ativar a série. Vencimento e geração de previsões não comprovam pagamento.

## ARQ-05.14 — Como representar um parcelamento?

Uma compra parcelada origina um compromisso com prazo definido. A [recorrência](../adr/ADR-026.md) gera compromissos sucessivos. A decisão trata do cronograma de compras com total e quantidade de parcelas conhecidos, inclusive na [FEATURE 09](../features/FEATURE-09.md).

| Alternativa | Representação | Consequência |
|---|---|---|
| A · Cronograma calculado | Persistir as condições e calcular as parcelas futuras sob demanda. Registrar exceções, vínculos e parcelas movimentadas. | Menos registros iniciais. Antecipação, importação e conciliação exigem reconstruir a posição de cada parcela. |
| B · Cronograma completo | Vincular à operação original um plano com todas as parcelas identificadas desde a confirmação. | Mais gravações iniciais. Cada parcela pode ser vinculada a uma fatura, antecipada ou ajustada com histórico. |

### Exemplo · Compra de R$ 1.000 em três vezes sem juros

Suponha um serviço integralmente consumido em janeiro, com faturas pagas de fevereiro a abril. Pelo [ADR-020](../adr/ADR-020.md), a despesa de janeiro é R$ 1.000. A obrigação é reconhecida uma vez. O cronograma distribui os vencimentos. A saída de caixa ocorre no pagamento das faturas.

| Parcela | Valor previsto | Obrigação restante após o pagamento integral correspondente |
|---|---:|---:|
| 1/3 | R$ 333,34 | R$ 666,66 |
| 2/3 | R$ 333,33 | R$ 333,33 |
| 3/3 | R$ 333,33 | R$ 0,00 |

### Decisão aprovada · [ADR-027](../adr/ADR-027.md)

**Opção B.** Preservar o cronograma confirmado pelo fornecedor ou emissor. Na ausência de valores individuais, distribuir as unidades monetárias mínimas restantes pelas primeiras parcelas, uma por parcela, e identificar os valores como previstos. Conferir se a soma corresponde ao total parcelado na mesma moeda. Tratar divergências explicitamente.

- Para planos importados em andamento sem total conhecido, a [PB-30](../contracts/30-parcelamentos.md) permite sugerir previsões para posições futuras ainda sem vínculo. Exigir confirmação separada para incluí-las no fluxo de caixa. A cobrança confirmada substitui somente a estimativa da mesma posição.
- Manter identidade estável por parcela. Reimportar uma parcela já vinculada deve preservar o registro existente. A inclusão na fatura não cria nova despesa. Na projeção de caixa, contar uma única vez as parcelas já incluídas em faturas.
- Manter a [simulação de antecipação total ou parcial](../features/FEATURE-16.md) fora dos registros efetivos. Distinguir antecipação de vencimento de pagamento efetivo. Registrar descontos separadamente e preservar o cronograma anterior e as liquidações realizadas.
- Vincular estornos à compra e alocar créditos conforme a evidência do emissor. Não presumir que um crédito de fatura cancela as parcelas futuras. Aplicar o [ADR-024](../adr/ADR-024.md).
- O período de consumo determina a competência. Serviços prestados ao longo de vários meses podem ter reconhecimento distribuído independentemente do cronograma de cobrança.

As questões 05.15, 05.16, 05.18 e 05.19 detalharão faturas, baixas parciais, arredondamento e encargos. Financiamentos da FEATURE 10 continuam adiados.

## ARQ-05.15 — Como organizar cartões, limites e faturas?

A [FEATURE 09](../features/FEATURE-09.md) requer cartões físicos e virtuais, limites individuais ou compartilhados e faturas por ciclo. A escolha define a unidade de cobrança e a relação com os instrumentos de compra.

| Alternativa | Estrutura | Consequência |
|---|---|---|
| A · Cartão como unidade de cobrança | Vincular ciclo, limite e fatura ao cartão principal. Vincular cartões dependentes a ele. | Menos conceitos iniciais. Trocar o cartão principal ou compartilhar limite entre faturas distintas exige regras adicionais. |
| B · Conta de crédito, instrumentos e limite separados | A conta de crédito reúne obrigações e faturas. Os cartões identificam a origem das compras. Um limite pode atender uma ou várias contas de crédito, com tetos individuais opcionais. | Preserva a continuidade da fatura quando um cartão é substituído. Exige validar vínculos e contabilizar cada comprometimento uma única vez. |

### Exemplo · Uma fatura e dois cartões

Considere um limite compartilhado de R$ 5.000, sem saldo anterior. O físico registra R$ 300 à vista e o virtual R$ 1.200 em três parcelas iguais, com a primeira neste ciclo. Supondo que o emissor comprometa o valor integral na compra, o limite comprometido é R$ 1.500, o disponível estimado é R$ 3.500, a fatura atual soma R$ 700 e as duas parcelas futuras somam R$ 800.

Um pagamento parcial de R$ 500 reduz a obrigação total para R$ 1.000. Restam R$ 200 da fatura e R$ 800 futuros, sem novos encargos. A recomposição do limite depende da informação ou regra do emissor. O limite disponível não compõe o saldo bancário.

### Decisão aprovada · [ADR-028](../adr/ADR-028.md)

**Opção B.** Separar a conta de crédito da conta bancária usada para pagar a fatura. Preservar a identidade dos instrumentos e os vínculos históricos. Consolidar o limite compartilhado uma única vez e aplicar as permissões por recurso da [REV-04](REVIEW.md).

- A [UX-34](../ux/34-primeira-fatura.md) prevê a primeira fatura pelo calendário do cartão, priorizando a data de processamento disponível. Permitir ajustar o ciclo e mostrar o cronograma completo antes de confirmar. Sem calendário suficiente, pedir a primeira fatura. Preservar condições comprovadas pelo emissor e parcelas liquidadas.
- Projetar o ciclo por fechamento e vencimento. Manter a data da compra separada da data de processamento. Conciliar a fatura prevista com a efetiva e revisar divergências, especialmente perto do fechamento.
- Vincular os itens às compras, [parcelas](../adr/ADR-027.md), encargos e créditos. Fechar a fatura não reconhece novamente despesas. Registrar pagamentos como liquidações da obrigação, com conciliação independente dos itens.
- Distinguir total fechado, pagamentos, créditos aplicados, saldo em aberto e parcelas futuras. Evitar duplicação na projeção de caixa. Preservar a evidência de estornos e a destinação dos créditos.
- Em compras internacionais, preservar valor e moeda originais, valor faturado, taxa e encargos quando conhecidos. Identificar estimativas até a confirmação do emissor.

A [UX-09](../ux/09-fatura.md) destaca inclusões, remoções, alterações de itens e vencimento mesmo com total idêntico. Manter acesso à composição completa e distinguir total vigente, pagamentos e saldo restante. Se outra revisão surgir durante o registro, interromper a confirmação e pedir nova conferência.

A [MD-10](../data-model/10-faturas.md) mantém uma fatura por conta de crédito e ciclo, com versões completas e imutáveis da composição. Somente uma versão pode estar vigente. As revisões preservam o compromisso e os pagamentos já registrados. Consultar as seções 05.16, 05.17 e 05.19 para pagamentos parciais, câmbio e encargos.

## ARQ-05.16 — Como alocar pagamentos e recebimentos parciais?

A [FEATURE 08](../features/FEATURE-08.md) exige baixas totais e parciais. Uma liquidação registra a movimentação efetiva de caixa. A alocação informa quais compromissos ela reduz. A [conciliação](../adr/ADR-025.md) identifica qual evidência externa corresponde ao movimento.

| Alternativa | Representação | Consequência |
|---|---|---|
| A · Baixa por compromisso | Cada baixa pertence a um compromisso. Um pagamento agrupado exige várias baixas internas conciliadas com a mesma linha bancária. | Menos entidades, mas exige agrupar as baixas para reconstruir ou reverter o pagamento original. |
| B · Liquidação com alocações | Uma liquidação distribui seu valor entre um ou mais compromissos. Cada compromisso aceita várias liquidações. | Preserva o movimento original. Exige controlar os resíduos e a concorrência nos dois lados. |

### Exemplo · Um débito para duas obrigações

O usuário confirma que um débito de R$ 750 paga R$ 500 da obrigação A e R$ 250 da obrigação B, inicialmente de R$ 400. A fica quitada, B permanece com R$ 150 em aberto e o débito pode estar 100% conciliado. Uma nova baixa de R$ 150 quita B. Não há nova despesa se o fato já foi reconhecido.

### Decisão aprovada · [ADR-029](../adr/ADR-029.md)

**Opção B.** Preservar a identidade do movimento. Em uma mesma moeda, o valor liquidado deve igualar a soma alocada mais o valor ainda sem destinação. Limitar cada alocação ao saldo ajustado do compromisso. Registrar descontos, juros e multas separadamente. Uma dívida de R$ 500 com desconto confirmado de R$ 20 pode ser quitada com R$ 480 de caixa.

Na [UX-08](../ux/08-diferenca.md), pedir primeiro o valor pago ou recebido. Se for inferior ao saldo em aberto, exigir escolha entre manter o restante pendente, aplicar desconto ou detalhar outra composição. Não pré-selecionar a resposta. Alterar o valor exige nova avaliação.

- Usar a destinação comprovada ou confirmada pelo usuário. Em uma fatura de cartão, alocar à fatura sem presumir a ordem de quitação de cada compra.
- Para um pagamento real de R$ 520 diante de R$ 500 devidos, preservar a saída integral. Tratar os R$ 20 como crédito quando comprovado ou como diferença a esclarecer. Não quitar outro compromisso automaticamente.
- Validar alocações atomicamente e impedir duplicidade e sobrealocação concorrente. Corrigir a destinação sem repetir o movimento de caixa. Se o próprio pagamento for revertido, reavaliar alocações e conciliações conforme o [ADR-024](../adr/ADR-024.md).
- Aplicar a mesma estrutura aos recebimentos. Consultar as regras cambiais e de encargos nas questões 05.17 e 05.19.

A [MD-09](../data-model/09-compromissos.md) reúne contas a pagar e a receber em financial.commitments. Cada pagamento ou recebimento permanece em financial.settlements. As alocações em financial.settlement_allocations exigem o mesmo workspace e a mesma direção nas duas referências.

## ARQ-05.17 — Arquitetura financeira multimoedas

### ARQ-05.17.1 — Como balancear o ledger multimoedas?

A [FEATURE 29](../features/FEATURE-29.md) distingue as moedas da conta, operação, liquidação e referência do workspace. A questão inicial é qual igualdade o motor deve validar em cada [lançamento](../adr/ADR-015.md). Nas duas opções, preservar valores nativos e impedir que cotações posteriores alterem liquidações históricas.

| Alternativa | Invariante | Consequência |
|---|---|---|
| A · Base monetária comum | Comparar débitos e créditos avaliados em uma base contábil comum, preservando os valores originais. | Menos partidas de conversão. Exige critérios históricos de avaliação e regras para diferenças de conversão e arredondamento. |
| B · Balanceamento por moeda | Exigir igualdade de débitos e créditos em cada moeda usando contas técnicas de conversão vinculadas à mesma operação. | Permite conferir os saldos nativos sem cotação de referência. Exige validar também a relação econômica entre as duas pontas e separar as contas técnicas dos recursos próprios. |

#### Exemplo · Transferência entre contas próprias

Hipótese de liquidação simultânea a 5,00 BRL por USD, com tarifa adicional de R$ 10. Na opção B, um lançamento contém as seguintes partidas.

| Conta | Moeda | Débito | Crédito |
|---|---|---:|---:|
| Conversão interna em reais | BRL | 5.000 | — |
| Despesa com tarifa | BRL | 10 | — |
| Conta de origem | BRL | — | 5.010 |
| Conta de destino | USD | 1.000 | — |
| Conversão interna em dólares | USD | — | 1.000 |

O principal de R$ 5.000 corresponde a US$ 1.000. A tarifa permanece separada da taxa. Mesmo que ambas as partidas em USD fossem alteradas para US$ 900, o lançamento continuaria balanceado por moeda. Validar também os valores liquidados contra a taxa informada, quando conhecida, e a evidência de cada ponta.

#### Decisão aprovada · [ADR-030](../adr/ADR-030.md)

**Opção B.** Vincular as partidas de conversão, preservar valores, direção da taxa, origem e data de efeito. Excluir as contas técnicas dos recursos próprios, das receitas e das despesas de consumo. Não apresentar o principal de uma transferência própria como receita ou despesa.

Em uma [liquidação](../adr/ADR-029.md) de uma obrigação em USD paga em BRL, preservar o valor que saiu da conta em BRL e o montante baixado em USD. Controlar cada residual na moeda correspondente.

A primeira validação trata apenas do balanceamento. A ARQ-05.17 ainda deve detalhar diferenças cambiais, taxas de consolidação, cotações ausentes e conversões entre datas distintas. Precisão, encargos e transferências seguem nas questões 05.18 a 05.20.

### ARQ-05.17.2 — Como administrar moedas e taxas de câmbio?

A decisão resolve a [questão funcional 3](../features/PENDING.md) sobre atualização automática e entrada manual. A [FEATURE 31](../features/FEATURE-31.md) reúne as configurações de moedas e fontes. O motor Financial valida e aplica os valores.

| Opção | Política de referência | Consequência |
|---|---|---|
| A · Referência centralizada | Uma política global seleciona cotações automáticas. A informação manual fica restrita à operação específica. | Simplifica a administração. O workspace depende da cobertura da política global para avaliações próprias. |
| B · Referências globais e locais | Combinar coleta automática global com cotações manuais de referência por workspace e taxas próprias de cada operação. | Permite cobrir necessidades locais. Exige escopo, vigência, prioridade e histórico explícitos. |

#### Decisão aprovada · [ADR-031](../adr/ADR-031.md)

**Opção B.** Administrar globalmente o catálogo ISO 4217, a ativação de moedas e as fontes habilitadas. Preservar consultas históricas após a desativação. Coletar por par e periodicidade configurada, com deduplicação e monitoramento. A escolha de provedores permanece aberta.

- Separar finalidade de origem. Uma taxa aplicada pode ser informada pelo usuário ou importada. Uma cotação de referência pode vir de coleta automática ou de entrada manual autorizada.
- Para liquidações, preservar as evidências e a taxa aplicada quando conhecida. Se apenas os valores das pontas forem conhecidos, identificar a taxa calculada como implícita e registrar se incorpora encargos. Sinalizar divergências entre condições contratadas e liquidação observada.
- A [UX-36](../ux/36-cotacoes-manuais.md) exige prévia e confirmação explícita para substituir a referência manual no intervalo escolhido. Preservar os trechos externos, a referência temporal original e as avaliações com corte de conhecimento anterior. Não alterar valores liquidados.
- Para uma avaliação, priorizar a referência manual local explicitamente ativada para o par, finalidade e intervalo. Em seguida, usar a política automática vigente. Impedir sobreposição ambígua. Respeitar permissões e isolamento por workspace.
- Preservar direção, valor, finalidade, fonte, escopo, instante de referência, instante de conhecimento, revisão e autoria quando aplicável. Identificar a versão usada em cada análise. Correções preservam o histórico conforme [ADR-019](../adr/ADR-019.md) e [REV-07](REVIEW.md).

Exemplo hipotético para USD → BRL. Uma compra de US$ 100 liquidada a 5,12 sem encargos debita R$ 512. A referência automática de 5,00 ou uma referência local de 5,08 podem valorar um saldo de US$ 100 em R$ 500 ou R$ 508. Nenhuma altera o débito de R$ 512.

### ARQ-05.17.3 — Como alocar liquidações entre moedas?

O [ADR-029](../adr/ADR-029.md) permite distribuir uma movimentação entre vários compromissos. O [ADR-030](../adr/ADR-030.md) exige conferir as duas pontas. A conversão é vinculada à alocação.

| Alternativa | Representação | Consequência |
|---|---|---|
| A · Uma conversão por liquidação | Todas as alocações compartilham um par e uma taxa. | Simples para pagamentos homogêneos. Um débito com vários pares ou taxas exige subdivisões internas para preservar sua relação com o extrato. |
| B · Conversão vinculada às alocações | Cada alocação entre moedas preserva o principal na moeda de caixa e o valor baixado na moeda do compromisso. Alocações com as mesmas condições podem compartilhar uma conversão. | Mantém um único movimento bancário e comporta taxas distintas. Exige validar os totais de cada conversão e impedir dupla contagem de encargos. |

#### Exemplo · Duas baixas de uma obrigação de US$ 1.000

Valores hipotéticos com tarifa adicional discriminada em reais. Cada linha representa uma liquidação confirmada.

| Baixa | Taxa em BRL por USD | Principal em BRL | Tarifa em BRL | Débito em BRL | Baixa em USD | Em aberto em USD |
|---|---:|---:|---:|---:|---:|---:|
| Primeira | 5,00 | 2.000 | 10 | 2.010 | 400 | 600 |
| Segunda | 5,20 | 3.120 | 15 | 3.135 | 600 | 0 |

As duas opções cobrem o exemplo. A diferença aparece quando um único débito de R$ 2.100, sem encargos, paga US$ 300 a R$ 5 por dólar e EUR 100 a R$ 6 por euro. Com B, uma liquidação possui duas alocações de R$ 1.500 e R$ 600. O extrato continua apresentando um único débito.

#### Decisão aprovada · [ADR-032 e invariantes FX-01 a FX-12](../adr/ADR-032.md)

**Opção B.** Na moeda de caixa, conferir a soma do principal alocado, dos encargos incluídos no movimento e de eventual residual sem destinação. Na moeda de cada compromisso, controlar a baixa e o saldo pendente. Ligar a conversão a taxas e evidências confirmadas conforme o [ADR-031](../adr/ADR-031.md). Não presumir quitação por uma referência estimada.

Se as pontas ocorrerem em dias diferentes, registrar lançamentos balanceados por data, vinculados pela conversão e por uma conta transitória até a confirmação da outra ponta. Preservar as datas de efeito e de conhecimento. Uma reentrega da confirmação não pode gerar nova baixa.

### ARQ-05.17.4 — Como representar diferenças cambiais nos indicadores?

#### ARQ-05.17.4.1 — Representação das variações cambiais

Para a gestão pessoal, distinguir a diferença realizada sobre a parte liquidada da variação de avaliação da posição ainda aberta. A decisão trata de indicadores gerenciais. O ledger preserva as partidas nativas e os encargos efetivos.

| Alternativa | Tratamento | Consequência |
|---|---|---|
| A · Indicadores derivados | Financial calcula os efeitos a partir das alocações, bases históricas e cotações versionadas. Analytics apresenta séries reconstruíveis. | Evita lançar reavaliações periódicas no ledger. Exige identificar a base e a versão de cada avaliação. |
| B · Lançamentos de avaliação | Registrar diferenças em contas específicas na moeda de avaliação, separadas dos saldos bancários. | Facilita extrair resultados cambiais diretamente do livro. Exige controlar reavaliações, reversões e mudanças de moeda de referência. |

#### Exemplo · Obrigação parcialmente paga

Exemplo independente em BRL. Uma obrigação de US$ 1.000 foi inicialmente avaliada a R$ 5,00 por dólar. O usuário paga US$ 400 a R$ 5,20, com tarifa adicional de R$ 10. No corte seguinte, a referência está em R$ 5,10.

| Componente | Cálculo | Resultado |
|---|---|---|
| Saída efetiva de caixa | 400 × 5,20 + 10 | R$ 2.090 |
| Perda realizada no principal pago | 400 × (5,20 − 5,00) | R$ 80 |
| Obrigação remanescente | 600 × 5,10 | R$ 3.060 |
| Perda não realizada acumulada | 600 × (5,10 − 5,00) | R$ 60 |

A tarifa é um encargo separado. Não somar R$ 80 ao desembolso já registrado. Se os US$ 600 forem depois quitados a R$ 5,15, a perda realizada dessa parcela será R$ 90. A variação em aberto cairá de R$ 60 para zero. O impacto adicional desde o corte anterior será R$ 30, sem encargos novos.

#### Decisão aprovada · [ADR-033](../adr/ADR-033.md)

**Opção A.** Identificar moeda e base histórica da avaliação, corte de conhecimento, fonte e versão das taxas. Para obrigações, a valorização da moeda devida aumenta o custo. Para direitos a receber, aumenta o valor esperado. No período, combinar o resultado realizado no intervalo com a mudança do resultado não realizado entre os cortes, usando a mesma base e sinais consistentes.

Preservar esses componentes separados de consumo, receitas operacionais e fluxo de caixa. Sinalizar base histórica insuficiente em vez de assumir diferença zero. O tratamento fiscal está fora desta decisão.

#### ARQ-05.17.4.2 — Base de custo histórica

**Opção A aprovada** · [ADR-034](../adr/ADR-034.md). Usar custo médio ponderado móvel para fins gerenciais e preservar cada aquisição. Foram consideradas as alternativas FIFO, identificação específica e múltiplos métodos configuráveis.

Três compras de US$ 1.000 a R$ 5,00, R$ 5,20 e R$ 5,40 resultam em custo médio de R$ 5,20 por dólar. Converter US$ 1.000 a R$ 5,60 sem encargos realiza ganho de R$ 400 e deixa custo remanescente de R$ 10.400.

A [RN-01.02](../business-rules/01-nucleo-financeiro.md) aprovou a opção B para o agrupamento por conta e moeda. Transportar o custo proporcional nas transferências próprias na mesma moeda e sinalizar bases incompletas sem presumir custo zero.

### ARQ-05.17.5 — Como consolidar posições e fluxos em uma moeda de referência?

A [FEATURE 29](../features/FEATURE-29.md) prevê uma referência por workspace. A decisão trata da taxa de apresentação de cada indicador, preservando saldos nativos e valores liquidados. As duas opções respeitam o escopo de contas autorizadas e selecionadas.

| Alternativa | Critério | Consequência |
|---|---|---|
| A · Cotação única do corte | Converter posições e fluxos do período pela mesma cotação de encerramento. | Facilita comparações a câmbio constante. O equivalente atribuído a um fluxo passado varia com o corte escolhido. |
| B · Critério por indicador | Avaliar posições pela cotação de cada corte e fluxos pela conversão efetiva ou referência histórica da data de efeito. | Preserva a leitura histórica. Exige explicar a diferença entre a variação do saldo consolidado e o fluxo do período. |

#### Exemplo · Saldo em USD apresentado em BRL

A abertura de US$ 1.000 a R$ 5,00 equivale a R$ 5.000. Uma entrada externa de US$ 200, mantida em dólares, equivale a R$ 1.020 pela referência de R$ 5,10 do dia. Ao fim do período, US$ 1.200 a R$ 5,30 equivalem a R$ 6.360. Sem outras mudanças, o aumento de R$ 1.360 se decompõe em R$ 1.020 de fluxo e R$ 340 de efeito cambial. Na opção A, a entrada apareceria como R$ 1.060.

#### Decisão aprovada · [ADR-035](../adr/ADR-035.md)

A [UX-45](../ux/45-moeda-referencia.md) aplica a consolidação autorizada à prévia da troca. Permitir confirmação com lacunas sinalizadas. Recalcular por indicador nas novas consultas, preservando a referência das análises anteriores.

**Opção B.** Separar posição de encerramento, fluxos históricos e efeito cambial. Quando houver liquidação comprovada na moeda de apresentação, usar o valor efetivo no fluxo de caixa. Para competência, respeitar a data de reconhecimento. Avaliar períodos históricos com o corte de conhecimento pertinente. Identificar escopo, moeda, fonte, data e versão das taxas.

Eliminar o principal de transferências internas quando as duas contas integrarem o consolidado. Preservar encargos e evidenciar diferenças de avaliação. Destacar mudanças de escopo separadamente. Não classificar resíduos inexplicados como variação cambial. Se faltar cotação, sinalizar a cobertura parcial sem atribuir valor zero à posição.

### ARQ-05.17.6 — Como avaliar uma posição sem cotação direta disponível?

O [ADR-031](../adr/ADR-031.md) prioriza a referência manual autorizada e vigente para o par, finalidade e workspace. Na ausência dela, aplicar a política automática. Uma falha do provedor não invalida uma observação armazenada ainda elegível.

| Alternativa | Tratamento | Consequência |
|---|---|---|
| A · Somente referências diretas válidas | Consultar observações diretas elegíveis das fontes autorizadas por prioridade. Sem referência, sinalizar cobertura parcial. | Seleção simples e menor cobertura quando faltar um par. |
| B · Contingência controlada | Após as diretas válidas, permitir inversão, triangulação com uma moeda intermediária e, por último, referência direta anterior dentro da tolerância autorizada. | Amplia cobertura e exige rastrear o caminho, validar as datas e sinalizar defasagem. |

#### Decisão aprovada · [ADR-036](../adr/ADR-036.md)

**Opção B.** Para cada avaliação, usar somente observações positivas, autorizadas e compatíveis com a finalidade, a direção e os cortes de referência e de conhecimento. Uma revisão publicada depois do corte de conhecimento não pode ser usada para reproduzir o que era conhecido naquele instante. A reconstrução corrigida pode usar a revisão da mesma data de referência e deve identificar sua versão.

1. Selecionar a taxa direta válida, inclusive de fonte alternativa habilitada. Resolver empates por regra determinística versionada.
2. Na ausência de taxa direta, inverter uma referência compatível. Para referências simples, a inversa de 5,00 BRL por USD é 0,20 USD por BRL.
3. Se necessário, triangular por uma única moeda intermediária autorizada. Usar pernas compatíveis em tipo e corte temporal. Para EUR → USD a 1,10 e USD → BRL a 5,20, a taxa EUR → BRL é 5,72. Registrar ambas as observações e suas versões.
4. Sem caminho atual, admitir a última referência direta anterior apenas se a política de finalidade, par e calendário permitir. Exibir a data e a defasagem. Fora da tolerância, mostrar o subtotal e as posições sem conversão. Sem nenhuma posição avaliável, indicar total indisponível.
5. Manter consultas nativas e registros com valores comprovados disponíveis. Não usar uma estimativa para confirmar liquidações. Atualizar derivados afetados quando surgir a cotação, preservando análises anteriores.

A [MD-08](../data-model/08-cotacoes.md) separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações.

Indicar separadamente método de obtenção, atualidade e cobertura. A [RN-01.03](../business-rules/01-nucleo-financeiro.md) admite na avaliação patrimonial até uma publicação diária perdida, conforme o calendário do par, apenas para a última taxa direta anterior após esgotar as alternativas vigentes. Especificar os calendários e a compatibilidade entre fontes.

## ARQ-05.18 — Precisão monetária, escala e arredondamento

A [ARQ-03](ARQ-03-grpc.md) definiu strings decimais no Protobuf e Decimal no backend. A [ARQ-04](ARQ-04-data.md) definiu NUMERIC no PostgreSQL com precisão ampliada para taxas. A decisão atual trata da política de cálculo e do desempate padrão quando o sistema precisa produzir um valor monetário.

| Opção | Empate exato entre duas unidades | 10,005 em BRL | −10,005 em BRL |
|---|---|---:|---:|
| A · HALF_UP | Escolher o valor mais distante de zero. | 10,01 | −10,01 |
| B · HALF_EVEN | Escolher o valor cuja última casa mantida seja par. | 10,00 | −10,00 |

### Decisão aprovada · [ADR-037 e propriedades PREC-01 a PREC-10](../adr/ADR-037.md)

**Opção B como padrão interno.** Alternar a direção conforme a paridade evita empurrar todos os empates positivos para cima. Regras contratuais específicas e montantes comprovados prevalecem. Preservar os dados originais e sinalizar divergências de escala para validação.

- Separar precisão total de dígitos, escala da moeda e precisão de taxas e cálculos intermediários. Rejeitar valores não finitos. Limitar e validar magnitude e escala antes da persistência.
- Para conversão, manter a precisão de cálculo até o ponto de liquidação ou apresentação. Exemplo hipotético: US$ 1.000 a 5,123456 BRL por USD geram R$ 5.123,46. Reduzir a taxa para 5,12 antes da multiplicação produziria R$ 5.120,00.
- Em consolidações, somar valores de avaliação com precisão ampliada antes do arredondamento final. Somar liquidações efetivas pelos valores confirmados. Identificar diferenças de apresentação sem criar partidas financeiras.
- Em rateios, conservar o total em unidades mínimas. Aplicar a regra de [parcelas iguais](../adr/ADR-027.md) já aprovada. Para proporções desiguais, distribuir sobras pelos maiores restos fracionários, com desempate por ordem estável. Tratar o sinal sobre a magnitude e preservar o balanceamento exato por moeda.
- Centralizar as regras no motor financeiro, com versão e casos de verificação para empates positivos e negativos, moedas de diferentes escalas, resíduos e conversões. Evitar novo arredondamento implícito na persistência ou no cliente.

Dimensionar a precisão intermediária e os limites físicos de NUMERIC após definir os maiores valores, taxas e volumes de agregação suportados. A arquitetura deixou a definição física para a etapa 7. A [MD-06](../data-model/06-precisao.md) adota NUMERIC sem escala fixa na coluna. Financial e PostgreSQL validam finitude, magnitude e escala conforme a política versionada da unidade e da finalidade. Rejeitar frações incompatíveis sem arredondamento implícito.

## ARQ-05.19 — Como registrar tarifas, impostos, descontos, juros e multas?

O [ADR-029](../adr/ADR-029.md) preserva o principal e os ajustes separadamente. A decisão trata de como associar cada componente aos [lançamentos contábeis](../adr/ADR-015.md) e apropriar baixas parciais.

| Opção | Representação | Consequência |
|---|---|---|
| A · Lançamento individual por ajuste | Cada componente gera um lançamento balanceado próprio, mesmo quando cobrado simultaneamente com o principal. | Facilita reversões isoladas, mas exige agrupar lançamentos para reconstruir um débito bancário único. |
| B · Agrupamento por fato financeiro | Discriminar componentes em partidas do mesmo lançamento quando integram o mesmo fato e data. Criar lançamentos vinculados para fatos posteriores ou com ciclo independente. | Preserva a correspondência com o extrato e permite ajustes posteriores. Exige identidade por componente mesmo dentro de um lançamento composto. |

### Exemplos

Uma transferência própria de R$ 500 com tarifa simultânea de R$ 5 gera, em B, débitos de R$ 500 no destino e R$ 5 em despesa de tarifa, com crédito único de R$ 505 na origem. Uma tarifa debitada separadamente no dia seguinte exige lançamento próprio vinculado.

Em uma obrigação original de R$ 1.000, juros de R$ 25 e multa de R$ 20 elevam o devido a R$ 1.045. Um desconto confirmado de R$ 15 reduz o devido a R$ 1.030. Após pagamento de R$ 600, restam R$ 430 em aberto. O extrato comprova o pagamento, mas pode não indicar a distribuição entre principal e encargos.

### Decisão aprovada · [ADR-038 e invariantes COMP-01 a COMP-12](../adr/ADR-038.md)

**Opção B.** Registrar tipo, valor, moeda, sinal, origem, vínculo, data de efeito e condição de reconhecimento por componente. Preservar a distinção entre valor estimado e confirmado. Identificar se o valor já integra o total informado antes de somá-lo. Um imposto de R$ 20 incluído em uma cobrança total de R$ 120 não eleva a cobrança a R$ 140.

Priorizar a destinação comprovada pelo credor ou a regra contratual aplicável. Se faltar evidência, reconhecer a baixa confirmada no compromisso e sinalizar a composição pendente. Distinguir encargos reconhecidos dos efetivamente pagos. Não presumir uma ordem universal de apropriação.

Aplicar o mesmo critério a itens de cartões, parcelamentos, importações e conversões cambiais. Preservar idempotência e vínculos de conciliação. Corrigir componentes contabilizados conforme o [ADR-024](../adr/ADR-024.md). A classificação detalhada dos descontos e as regras específicas de cada produto serão refinadas posteriormente.

## ARQ-05.20 — Como registrar transferências entre contas próprias?

A [FEATURE 04](../features/FEATURE-04.md) abrange o registro de transferências previstas ou efetivadas. A aplicação não executa a transferência bancária. O [ADR-032](../adr/ADR-032.md) já prevê trânsito quando as pontas cambiais ocorrem em datas distintas. A questão é quando usar o trânsito também nas demais transferências.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Trânsito obrigatório | Separar envio e recebimento em lançamentos vinculados, mesmo quando confirmados juntos. | Fluxo uniforme, com mais partidas e vínculos a conferir nas transferências imediatas. |
| B · Trânsito conforme a efetivação | Quando ambos os efeitos estiverem confirmados juntos e tiverem a mesma data de efeito, registrar diretamente. Se o crédito ainda estiver pendente ou ocorrer em outra data, usar trânsito. | Reduz partidas no caso simples. Exige distinguir efetivação financeira de conciliação documental. |

### Exemplo · R$ 1.000 enviados com tarifa de R$ 10

Na opção B, com ambas as pontas confirmadas simultaneamente, debitar R$ 1.000 no destino e R$ 10 em despesa de tarifa, creditando R$ 1.010 na origem. Com envio confirmado em 10/01 e recebimento em 12/01, usar dois lançamentos.

| Data | Débitos | Créditos |
|---|---|---|
| 10/01 | R$ 1.000 em trânsito e R$ 10 em tarifa | R$ 1.010 na origem |
| 12/01 | R$ 1.000 no destino | R$ 1.000 em trânsito |

Até o crédito, o disponível nas contas diminui R$ 1.010 e há R$ 1.000 em trânsito. Após a conclusão, a redução líquida das duas contas é R$ 10. Se os extratos chegarem em dias diferentes, mas ambos os efeitos já tiverem sido confirmados, a importação apenas concilia as pontas.

### Decisão aprovada · [ADR-039](../adr/ADR-039.md)

**Opção B.** Uma operação reúne origem, destino, valores, datas, evidências e lançamentos. Previsão isolada não movimenta o ledger. Confirmar o recebimento posterior uma única vez e manter o vínculo com a saída. Não presumir a ponta ausente quando uma evidência chega primeiro.

- Conforme a [PB-28](../contracts/28-transferencias.md), exibir o crédito importado sem saída confirmada como pendência de conciliação. A confirmação manual da saída exige acesso às duas contas e validação das datas de efeito. O extrato posterior permite conciliar a saída já registrada.
- Aplicar o [ADR-025](../adr/ADR-025.md) à conciliação independente das pontas. Reimportar evidências não pode repetir a transferência.
- Preservar moedas, [conversões](../adr/ADR-032.md) e [encargos](../adr/ADR-038.md). Investigar diferenças antes de classificar tarifas ou dar baixa no saldo em trânsito.
- Respeitar o [escopo de consolidação](../adr/ADR-035.md) e as permissões. O principal não constitui receita ou despesa.
- A [UX-33](../ux/33-devolucoes.md) permite confirmar manualmente o crédito integral ou parcial que voltou à origem após débito confirmado, na moeda original e sem nova conversão. Baixar apenas o valor devolvido contra o trânsito na data efetiva. Conciliar o extrato posterior com o crédito existente, sem gerar receita ou repetir o lançamento.
- Tratar devolução real na data efetiva e corrigir erros conforme o [ADR-024](../adr/ADR-024.md). Se o valor voltar à origem antes de chegar ao destino, baixar o trânsito contra o crédito comprovado na origem. Reverter tarifas somente quando houver evidência.

## ARQ-05.21 — Como separar recursos para finalidades específicas?

A [questão funcional 2](../features/PENDING.md) foi resolvida com a aprovação de reservas virtuais vinculadas às contas da [FEATURE 02](../features/FEATURE-02.md). Uma reserva indica a destinação de recursos existentes. Uma meta define o objetivo e um compromisso registra uma obrigação. O [refinamento de 29/12/2026](../features/PENDING.md) aprovou separadamente subcontas com saldos próprios. A conta principal apenas consolida as subcontas autorizadas e incluídas, sem saldo próprio ou lançamentos diretos.

| Opção | Representação | Consequência |
|---|---|---|
| A · Valor informativo | Manter um valor desejado por finalidade, sem alocar frações dos saldos. | Simples, mas o mesmo recurso pode parecer destinado a vários objetivos. |
| B · Alocações por conta e moeda | Associar uma reserva a valores específicos em uma ou mais contas autorizadas. | Permite verificar a cobertura. Exige controlar concorrência, liberações e insuficiências posteriores. |

### Exemplo · Reserva e compromisso vinculados

Uma conta com R$ 10.000 tem R$ 3.000 destinados a emergências e R$ 2.000 a uma viagem. Restam R$ 5.000 sem destinação. Se R$ 800 da viagem já cobrem uma hospedagem a pagar, o compromisso e a reserva se sobrepõem nesse valor. Quando a hospedagem for paga pela mesma conta e o uso da reserva for confirmado, o saldo registrado cai para R$ 9.200 e a reserva da viagem para R$ 1.200. Permanecem R$ 5.000 sem destinação, na ausência de outros compromissos.

### Decisão aprovada · [ADR-040 e invariantes RES-01 a RES-15](../adr/ADR-040.md)

**Opção B.** Permitir criar, reforçar, liberar, realocar e consumir reservas com histórico auditável. A alocação virtual não altera o ledger financeiro, o extrato bancário ou o saldo registrado. A movimentação efetiva segue as regras financeiras existentes.

- Validar novas alocações de forma atômica contra recursos próprios elegíveis por conta e moeda. Excluir crédito e recursos em trânsito. Cada unidade monetária só pode integrar uma reserva por vez.
- Se uma movimentação real reduzir a cobertura, preservar o fato financeiro e sinalizar o déficit. Não reduzir reservas silenciosamente nem impedir a importação do movimento.
- Permitir vínculos com [metas](../features/FEATURE-14.md), [projetos](../features/FEATURE-15.md) e compromissos sem duplicar os valores. Controlar a sobreposição por valor vinculado, inclusive em usos parciais.
- Conforme a [PB-33](../contracts/33-reservas.md), sugerir a realocação virtual na mesma moeda até o menor valor entre déficit, parcela realocável e saldo livre positivo da outra conta no corte escolhido. Revalidar as duas contas e os vínculos ao confirmar. Registrar as alterações atomicamente sem transferir dinheiro.
- Financial controla as alocações. Planning consome os dados autorizados para acompanhar objetivos. A ARQ-05.22 detalha os saldos livre e comprometido.

## ARQ-05.22 — Quanto dos recursos atuais está livre?

A [ARQ-05.21](../adr/ADR-040.md) exige eliminar sobreposições entre reservas e compromissos. A escolha define até quando considerar as obrigações para estimar a parcela livre dos recursos atuais.

| Opção | Compromissos considerados | Consequência |
|---|---|---|
| A · Toda a vigência | Todo o saldo de obrigações confirmadas, independentemente do prazo. | Evidencia a cobertura integral com recursos atuais, mas inclui hoje parcelas com vencimento distante. |
| B · Horizonte explícito | Vencidos em aberto e valores confirmados a pagar até a data escolhida, inclusive. | Permite avaliar o curto prazo. Exige mostrar a data de corte, os compromissos posteriores e os sem vencimento conhecido. |

### Decisão aprovada · [ADR-041](../adr/ADR-041.md)

**Opção B.** Permitir escolher hoje, fim do mês, próximos 30, 60 ou 90 dias ou uma data personalizada. Exibir o corte inclusivo, os valores posteriores, os sem vencimento conhecido e o total de obrigações em aberto. Calcular os indicadores para o mesmo escopo autorizado, moeda e instante de consulta.

- **Disponível agora (D)** — Saldos próprios de uso imediato, descontando bloqueios comprovados ainda não refletidos. Excluir crédito e trânsito. Manter eventuais déficits visíveis.
- **Reservado (R)** — Alocações virtuais ativas nas contas do escopo, inclusive para objetivos posteriores ao horizonte. Mostrar insuficiências de cobertura por conta.
- **Comprometido até o corte (C)** — Saldo pendente dos compromissos abrangidos, após baixas e ajustes válidos. Considerar uma única vez parcelas incorporadas a faturas.
- **Sobreposição (V)** — Valor explicitamente vinculado entre as reservas e os compromissos incluídos no corte. Limitar cada vínculo à parcela remanescente de ambos os lados, sem reutilização.
- **Livre até o corte** — D − R − (C − V). Preservar resultados negativos como insuficiência. Receitas futuras e estimativas de consumo entram na projeção de caixa separada.

### Exemplo · Cobertura parcial

Com R$ 10.000 disponíveis, R$ 3.000 reservados e R$ 1.000 de hospedagem a pagar, uma cobertura de R$ 600 deixa R$ 6.600 livres até o vencimento. Após pagar a hospedagem usando R$ 600 da reserva, D cai a R$ 9.000, R a R$ 2.400 e C e V a zero. O resultado continua R$ 6.600.

Calcular por conta e moeda antes da [consolidação](../adr/ADR-035.md). Evidenciar compromissos sem conta de pagamento definida no total do workspace sem atribuí-los arbitrariamente a uma conta. Um resultado consolidado positivo pode coexistir com déficit em uma conta. Sinalizar conversões incompletas e não inferir cobertura por simples associação a uma mesma meta.

## ARQ-05.23 — É necessário bloquear períodos já conferidos?

O [ADR-023](../adr/ADR-023.md) permite fatos retroativos em períodos autorizados. O fechamento da fatura do cartão segue regras próprias.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Períodos sempre abertos | Aceitar ajustes autorizados e manter histórico auditável. | Menos etapas para corrigir dados. Uma importação tardia pode mudar um mês já conferido. |
| B · Fechamento opcional | Manter períodos abertos por padrão e permitir o bloqueio por conta até uma data inclusiva. | Protege a conferência. Exige permissão para reabrir e tratamento de pendências. |

### Decisão aprovada · [ADR-042](../adr/ADR-042.md)

**Opção B.** Manter períodos abertos por padrão. Permitir fechamento por conta até uma data inclusiva, mantendo as consultas autorizadas. Aplicar a mesma validação no servidor para operações manuais, importações, automações e workers. Verificar a data de efeito em todas as contas afetadas, inclusive a data original de uma correção. Se uma delas estiver bloqueada, impedir a operação inteira e indicar a pendência ao usuário autorizado.

A [PB-29](../contracts/29-fechamento.md) exige revalidar o impacto das pendências antes de avançar o corte. Impedir o fechamento se houver impacto possível no saldo ou incerteza. Manter os avisos sem impacto financeiro visíveis até a resolução.

Uma tarifa de janeiro importada em fevereiro após o fechamento de janeiro fica pendente. Para registrá-la em janeiro, um usuário autorizado deve reabrir o período com justificativa. Registrar autor, data e motivo, preservar a visão anterior e recalcular os saldos afetados antes de nova conferência. Manter a data original da tarifa.

## ARQ-05.24 — O que significa excluir um registro financeiro?

O [ADR-024](../adr/ADR-024.md) já exige preservar partidas contabilizadas e corrigir seus efeitos por reversão vinculada. A questão é como representar a retirada de registros da operação cotidiana sem perder a trilha de auditoria.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Exclusão lógica uniforme | Marcar o registro de negócio como excluído após resolver seus efeitos e preservar as partidas. | Simplifica a interface, mas exige que cada consulta diferencie visibilidade e validade financeira. |
| B · Ação conforme o estado | Descartar rascunhos sem vínculos, cancelar compromissos em aberto, arquivar cadastros usados e reverter lançamentos indevidos. | Explicita o efeito de cada ação. Exige validar estados e dependências. |

### Decisão aprovada · [ADR-043](../adr/ADR-043.md)

**Opção B.** Reservar a exclusão lógica para rascunhos sem efeitos nem vínculos. Arquivar contas, categorias e cartões já utilizados, preservando as referências históricas. Cancelar compromissos em aberto quando a obrigação deixar de existir. Em compromissos parcialmente pagos, preservar as baixas e cancelar apenas o residual. Para corrigir uma duplicata contabilizada, reverter somente o lançamento indevido, respeitando o [fechamento por conta](../adr/ADR-042.md).

A [PB-25](../contracts/25-arquivamento.md) detalha o arquivamento. O motor verifica saldos, posições por ativo e dependências ao gravar. Manter as obrigações que possam seguir integralmente por registro ativo já vinculado, inclusive parcelas de cartão substituído.

Por exemplo, se R$ 400 de uma obrigação de R$ 1.000 já foram pagos e o credor dispensou o restante, cancelar os R$ 600 pendentes. O extrato mantém a saída de R$ 400. Uma devolução efetiva seria registrada separadamente na data em que ocorreu.

## ARQ-05.25 — Como evitar efeitos duplicados e conflitos simultâneos?

A [ARQ-03](ARQ-03-grpc.md) já exige controle de versão e chave de idempotência por usuário, workspace e operação. A [REV-08](REVIEW.md) estende a proteção a reentregas, automações e confirmações de IA. A escolha aqui é como proteger recursos financeiros compartilhados entre intenções distintas.

Em ambas as opções, verificar conteúdo e autorização. Gravar chave, resultado, efeitos financeiros e [outbox](../adr/ADR-009.md) na mesma transação. Após perda de conexão, repetir a mesma intenção com a mesma chave deve recuperar o resultado autorizado sem repetir a operação. Rejeitar a reutilização da chave com conteúdo diferente. Para eventos e recorrências, preservar também a identidade de origem entre tentativas.

| Opção | Controle de concorrência | Consequência |
|---|---|---|
| A · Otimista | Validar as versões de todos os recursos que protegem a regra e rejeitar gravações desatualizadas. | Evita bloqueios explícitos antecipados. Disputas frequentes podem exigir várias tentativas. |
| B · Híbrido | Manter versões e, para recursos disputados, bloquear por pouco tempo as linhas relevantes no PostgreSQL em ordem estável. | Permite revalidar limites compartilhados antes da gravação. Exige controlar esperas e tratar impasses. |

### Decisão aprovada · [ADR-044](../adr/ADR-044.md)

**Opção B.** Usar versões para detectar edições desatualizadas. Adquirir bloqueios curtos em ordem estável no PostgreSQL, inclusive nas transferências e conciliações. Ao disputar saldos, reservas ou baixas, proteger os recursos envolvidos, reler valores e conferir o [fechamento](../adr/ADR-042.md) na transação. Não manter bloqueios enquanto se aguarda confirmação humana ou serviço externo. Usar restrições de unicidade para impedir que duas transações registrem a mesma chave no mesmo escopo. Limitar novas tentativas automáticas a falhas transitórias, preservando a intenção original.

Por exemplo, duas pessoas tentam alocar R$ 400 cada ao mesmo compromisso com R$ 600 em aberto. Após a primeira baixa, restam R$ 200. A segunda alocação de R$ 400 deve ser recusada para revisão, sem redução automática. Se ambos os pagamentos já ocorreram no banco, preservar os dois fatos e tratar o valor sem destinação segundo o [ADR-029](../adr/ADR-029.md).

## ARQ-05.26 — Como relacionar orçamento, projeções, metas e projetos aos fatos financeiros?

Conforme as [REV-03 e REV-04](REVIEW.md), Financial fornece fatos, saldos e baixas por contratos públicos autorizados. Planning mantém planos, projeções e simulações. As duas opções preservam [competência e caixa](../adr/ADR-020.md) e mantêm estimativas fora do livro financeiro.

| Opção | Integração | Consequência |
|---|---|---|
| A · Apuração por filtros | Cada plano consulta os fatos por categoria, período e projeto, sem vínculo entre item previsto e fato. | Exige menos cadastro, mas dificulta identificar qual previsão foi atendida parcialmente. |
| B · Vínculos por valor | Combinar filtros com vínculos explícitos entre itens planejados e fatos, inclusive parciais. | Permite explicar diferenças e atualizar o restante previsto. Exige controlar os valores atribuídos e rever vínculos após correções. |

### Decisão aprovada · [ADR-045](../adr/ADR-045.md)

**Opção B.** Permitir vínculos N:M por valor entre itens planejados e fatos financeiros, inclusive parciais. Usar a competência para comparar despesas com o [orçamento](../features/FEATURE-12.md) e os custos do [projeto](../features/FEATURE-15.md). No [fluxo de caixa](../features/FEATURE-13.md), separar pagamentos realizados, obrigações abertas e estimativas ainda aplicáveis. Substituir apenas a parcela prevista já coberta por um compromisso. Manter as [metas](../features/FEATURE-14.md) vinculadas às [reservas](../adr/ADR-040.md) sem tratá-las como despesas. No [vínculo opcional com um projeto](../features/PENDING.md), distinguir o progresso da meta da cobertura do orçamento e contar cada alocação uma única vez.

Conforme a [PB-32](../contracts/32-rateios.md), Financial calcula a sugestão proporcional na moeda de origem quando uma correção reduz o valor disponível abaixo do total atribuído. Planning suspende o rateio incompatível e exige confirmação antes de aplicar a revisão. A correção do fato independe dessa confirmação.

Limitar atribuições dentro de cada plano ao valor do fato. Um mesmo fato pode aparecer em visões diferentes e entra uma única vez no consolidado. Respeitar permissões de conta e projeto também nos totais derivados. Reavaliar os vínculos após cancelamentos e reversões, sinalizando recálculos pendentes conforme o [ADR-023](../adr/ADR-023.md).

No cenário provável, a [RN-02.01](../business-rules/02-planejamento.md) parte do caixa realizado. Sem nova data prevista, incluir o residual a pagar vencido uma única vez no primeiro dia projetado e listar o residual a receber vencido fora do saldo. Usar a nova data prevista quando informada, preservando o vencimento original.

Conforme a [RN-02.02](../business-rules/02-planejamento.md), para despesas variáveis com estimativa histórica, Financial fornece mínimo, média aritmética e máximo das três últimas ocorrências comparáveis, autorizadas e integralmente liquidadas da mesma série e moeda. Planning aplica esses valores aos cenários otimista, provável e pessimista, respectivamente. Preservar ajustes manuais e substituir a previsão pelo residual confirmado em todos os cenários.

Na [UX-11](../ux/11-simulacao.md), comparar sem compra, à vista e parcelado na mesma base. Mostrar o custo integral, as parcelas fora do período e os saldos mensais. Apurar déficits pela série diária. Manter as hipóteses independentes e salvar somente a pedido.

Na [UX-42](../ux/42-simulacoes-salvas.md), se o espaço e a simulação continuarem acessíveis, permitir iniciar outra simulação com hipóteses ainda autorizadas e comprovadamente independentes das fontes restritas. Solicitar nova seleção de fontes. Omitir campos de origem incerta e impedir comparações que revelem dados revogados. Planning pede nova base autorizada a Financial. O cálculo não movimenta valores nem cria compromissos.

A [MD-11](../data-model/11-simulacoes.md) preserva hipóteses, fontes, datas, métodos e resultados de cada versão salva. Reabrir exige revalidar o acesso às fontes. Recalcular somente a pedido e salvar a atualização em nova versão, sem alterar os fatos observados.

A [UX-12](../ux/12-orcamento.md) permite remanejar margem entre categorias do mesmo orçamento e período. Mostrar os dois limites antes e depois, a margem restante e o impacto no acúmulo opcional. Exigir confirmação e preservar o limite base recorrente, o total planejado, as despesas reconhecidas e o caixa.

Na [UX-43](../ux/43-encerramento-projetos.md), somente o titular vigente pode confirmar “Atividades concluídas” após revisar as pendências autorizadas. Preservar compromissos, reservas e metas. Mostrar a situação financeira separadamente, sem afirmar quitação quando a cobertura for insuficiente. O encerramento não altera o saldo livre. Continuar projetando o residual de cada obrigação uma vez e vincular as liquidações efetivas sem repetir a despesa.

Na [UX-13](../ux/13-meta-projeto.md), exibir juntos o progresso da meta e a cobertura do projeto. Mostrar a referência, o percentual e o valor que falta em cada caso. Identificar a reserva comum sem somar as diferenças. Alterar o orçamento atualiza a cobertura e preserva o alvo da meta. Revalidar o acesso às fontes conforme a [PB-33](../contracts/33-reservas.md).

Na [UX-44](../ux/44-orcamentos-recorrentes.md), Planning recalcula limites e transporte com despesas autorizadas do motor financeiro. Após confirmação, reavaliar os [alertas](../ux/32-alertas-planejamento.md) afetados. Preservar caixa, liquidações e reservas.

A [MD-12](../data-model/12-planejamento.md) mantém orçamentos e projetos independentes e usa uma estrutura comum para planos, itens e atribuições por valor. Cada fato entra uma vez no consolidado autorizado. O vínculo opcional da meta com um projeto preserva as permissões e não duplica reservas.

### Exemplo · Hospedagem de uma viagem

Para um limite de R$ 1.200, a hospedagem concluída custou R$ 1.000. Foram pagos R$ 400 e faltam R$ 600. A categoria e o projeto mostram a mesma despesa de R$ 1.000. O consolidado reconhece R$ 1.000 uma vez. Os R$ 200 de folga no orçamento não geram uma saída prevista automática. Em uma categoria recorrente com [acúmulo habilitado](../features/FEATURE-12.md), essa margem aumenta apenas o limite de planejamento do período seguinte.

## ARQ-05.27 — Como o assistente prepara uma ação financeira para confirmação?

A [FEATURE 22](../features/FEATURE-22.md) prevê consultas e preparação de ações. Nas duas opções, Intelligence interpreta pedidos e explica resultados. Financial calcula os efeitos financeiros e Planning projeta cenários por contratos públicos autorizados. O LLM não calcula valores nem grava operações. O servidor valida a ação e o usuário confirma a alteração.

| Opção | Fluxo | Consequência |
|---|---|---|
| A · Formulário preenchido | O assistente encaminha os dados para a tela comum de edição e confirmação. | Reaproveita a interface existente. O usuário precisa conferir o impacto no contexto do formulário. |
| B · Proposta com prévia versionada | O servidor prepara uma proposta identificada com dados, versões e efeitos calculados. O usuário revisa e confirma a versão exibida. | Facilita comparar antes e depois. Exige controlar validade, alterações e confirmações repetidas. |

### Decisão aprovada · [ADR-046](../adr/ADR-046.md)

**Opção B.** Mostrar valores, moedas, recursos afetados e impacto antes da confirmação. Pedir esclarecimento quando faltar uma informação necessária. Vincular a confirmação ao usuário, workspace e versão da proposta. Revalidar no servidor permissões, dados e regras aplicáveis ao executar. Se o impacto mudar, apresentar nova prévia para confirmação. Se o acesso for revogado, bloquear a ação e proteger os dados. Aplicar o [ADR-044](../adr/ADR-044.md) para evitar duplicidade.

A [PB-35](../contracts/35-propostas.md) exige que Financial grave a seleção confirmada de uma mensagem em uma transação. Preservar operações compostas indivisíveis. Revalidar todos os efeitos e impedir aplicação parcial. Uma resposta perdida exige consultar o recibo do grupo.

Permitir alteração ou cancelamento. Impedir a execução de versões canceladas, substituídas ou expiradas. Registrar a versão confirmada e o resultado para auditoria. A prévia não altera saldos nem mantém bloqueios enquanto o usuário decide. Preservar as operações manuais e os cálculos determinísticos sem o provedor de IA conforme a [REV-05](REVIEW.md). A escolha de modelos e a orquestração permanecem na ARQ-06.

### Exemplo · Replanejamento de viagem

O usuário pede para transferir R$ 300 do limite de passagens para passeios. Planning mostra passagens de R$ 5.000 para R$ 4.700 e passeios de R$ 1.000 para R$ 1.300. O orçamento total continua em R$ 11.000 e o saldo bancário permanece igual. Se alguém alterar um desses limites antes da confirmação, recalcular e solicitar nova confirmação dos valores atualizados.

## ARQ-05.28 — Como preparar o motor para investimentos e financiamentos futuros?

A [FEATURE 10](../features/FEATURE-10.md) e a [FEATURE 11](../features/FEATURE-11.md) continuam adiadas. Na V1.0, parcelas de financiamentos podem ser registradas como compromissos comuns. A questão é quanto definir agora sobre a ligação futura desses produtos com o motor.

| Opção | Preparação na V1.0 | Consequência |
|---|---|---|
| A · Adiar o detalhamento | Manter a referência genérica da operação ao produto e decidir os critérios de integração ao iniciar cada funcionalidade. | Menos decisões antecipadas. Exige revisar depois como vincular pagamentos históricos a contratos e ativos. |
| B · Documentar regras de integração | Definir agora como preservar identidade, origem e efeitos financeiros ao incorporar produtos futuros. Deixar modelos e cálculos especializados para as respectivas funcionalidades. | Reduz o risco de duplicar movimentos na transição. Exige verificar os critérios com exemplos de ambos os produtos. |

### Decisão aprovada · [ADR-047](../adr/ADR-047.md)

**Opção B.** Reutilizar a [operação financeira e suas partidas](../adr/ADR-015.md) e os [componentes financeiros](../adr/ADR-038.md). Preservar os identificadores das operações e baixas, datas, valores, moedas e taxas liquidadas. Vincular fatos existentes após validação, sem recriar pagamentos. Manter cálculos específicos de contratos e posições fora do núcleo comum. Não antecipar tabelas, serviços ou funcionalidades na V1.0.

- **Financiamento futuro.** Uma parcela de R$ 1.000 já paga poderá ser vinculada ao contrato. Se comprovados R$ 800 de principal e R$ 200 de juros, a decomposição deve preservar uma única saída de R$ 1.000. Eventuais correções contábeis seguem o [ADR-024](../adr/ADR-024.md).
- **Investimento futuro.** Uma compra de dez unidades por R$ 50 cada, sem taxas, gera uma saída de R$ 500 na conta de origem. Uma cotação posterior de R$ 55 por unidade altera a avaliação da posição para R$ 550 sem produzir uma entrada de caixa de R$ 50.

## ARQ-05.29 — Qual fuso determina o dia financeiro?

O [ADR-021](../adr/ADR-021.md) já separa datas civis de instantes técnicos. Uma data de vencimento ou de efeito explicitamente informada e validada permanece no dia civil de origem. A escolha é como derivar uma data quando o fato é conhecido apenas por um instante.

| Opção | Regra para derivar o dia | Consequência |
|---|---|---|
| A · Fuso único do workspace | Converter todos os instantes pelo fuso financeiro do workspace. | Simplifica os cortes, mas pode divergir do extrato de uma conta em outro fuso. |
| B · Fuso da operação com padrão do workspace | Usar o fuso financeiro definido pela origem ou conta quando aplicável. Nos demais casos, usar o do workspace. | Permite respeitar o calendário da conta. Exige registrar a regra usada e tratar ambiguidades. |

### Decisão aprovada · [ADR-048](../adr/ADR-048.md)

**Opção B.** Quando faltar a data civil, usar primeiro o fuso financeiro explícito e confiável da origem, depois o configurado para a conta e, por fim, o do workspace. Um instante em UTC, por si só, não define o calendário financeiro da origem. Registrar o instante, o fuso aplicado e a data de efeito. Usar identificadores regionais IANA de fuso, como America/Sao_Paulo. Pedir revisão quando a hora local for ambígua ou inexistente e os dados não permitirem identificar o instante.

Usar o fuso do workspace para o dia de referência dos relatórios compartilhados. Agrupar as operações pelas datas de efeito já registradas. A troca de fuso do aparelho só muda a apresentação dos instantes. Mudanças de configuração valem para novas derivações e preservam o histórico e os [períodos fechados](../adr/ADR-042.md). Manter os vencimentos de [recorrências](../adr/ADR-026.md) em datas civis e evitar duplicar ocorrências ao mudar de fuso.

### Casos propostos para a [L07](GAPS.md)

- **Virada do mês.** Em 01/02 às 01h30 UTC, uma conta em UTC−03 está em 31/01 às 22h30. Sem data civil explícita, registrar 31/01 nessa conta, mesmo que o workspace esteja em UTC. Se o extrato trouxer data de efeito válida de 01/02, preservar 01/02.
- **Viagem ou troca de fuso.** Um vencimento em 10/02 permanece em 10/02 em qualquer aparelho. Alterar o fuso do workspace não desloca lançamentos já registrados nem reabre janeiro.

A L07 permanece aberta. A apresentação regional de datas e números e a escolha de idioma pertencem à L08 na ARQ-11.

## ARQ-05.30 — Como identificar cada criptoativo?

A [FEATURE 32](../features/FEATURE-32.md) exige distinguir o ativo do local onde o usuário o mantém. A identificação precisa evitar a soma indevida de tokens com o mesmo símbolo e preservar as unidades de cada ativo.

| Opção | Identificação | Consequência |
|---|---|---|
| A · Catálogo por carteira | Cada carteira mantém seu cadastro de ativos. O usuário vincula os correspondentes para consolidar. | Simplifica o cadastro inicial, mas exige conciliar identidades entre carteiras e pode fragmentar o histórico. |
| B · Catálogo compartilhado no workspace | Um identificador estável por ativo, referenciado por várias carteiras, com rede e contrato ou identificador nativo quando aplicáveis. | Facilita transferências e consolidação. Exige tratar homônimos, redes distintas e dados incompletos. |

### Decisão aprovada · [ADR-049](../adr/ADR-049.md)

**Opção B.** Usar o símbolo para exibição. Identificar o ativo nativo pela rede e os tokens pela rede e pelo identificador próprio do protocolo. Manter separados ativos de redes diferentes até avaliar um agrupamento explícito para apresentação. Se a corretora fornecer apenas um símbolo ambíguo, manter a posição identificada como pendente de revisão e evitar consolidação automática. Aplicar as permissões de cada carteira também aos totais conforme a [REV-04](REVIEW.md).

Na [UX-37](../ux/37-cadastro-cripto.md), sugerir fontes habilitadas pelo catálogo autorizado e exigir confirmação específica do vínculo com o ativo do espaço. Verificar rede, identidade do protocolo e unidade. Permitir concluir sem fonte automática. Não revelar outras carteiras nem inferir identidade pelo símbolo.

Por exemplo, 0,03 BTC na corretora e 0,02 BTC na carteira pessoal somam 0,05 BTC quando ambos representam o mesmo ativo confirmado e as duas carteiras estão autorizadas. Dois tokens com símbolo igual e contratos diferentes mantêm posições independentes.

As questões 05.32 a 05.36 complementam a identidade com precisão, negociações, taxas, avaliação e partidas de quantidade.

## ARQ-05.31 — Como organizar carteiras, redes e locais de armazenamento?

O [ADR-049](../adr/ADR-049.md) identifica o ativo. A [FEATURE 32](../features/FEATURE-32.md) organiza as posições por local de guarda.

| Opção | Organização | Consequência |
|---|---|---|
| A · Carteira por rede | Criar um cadastro por combinação de local e rede. | Facilita a conferência por rede. Multiplica cadastros e exige separar saldos de corretoras que não indicam rede. |
| B · Carteira por local | Representar cada conta de corretora ou carteira pessoal por um cadastro que reúne posições em uma ou mais redes. | Aproxima o extrato da organização do usuário. Exige filtros e validação de identidade por posição. |

### Decisão aprovada · [ADR-050](../adr/ADR-050.md)

**Opção B.** Permitir várias carteiras na mesma instituição e várias posições por carteira. A rede do ativo vem do catálogo. Registrar separadamente a rede usada em uma transferência quando conhecida. As redes disponíveis para saque em uma corretora não representam saldos adicionais. Manter posições ambíguas em revisão.

Permitir nome, tipo, instituição opcional, extrato, arquivamento com histórico e seleção para consolidação. Respeitar as permissões por carteira inclusive nos filtros e totais. O acompanhamento manual dispensa endereços públicos e não aceita chaves privadas ou frases de recuperação.

Por exemplo, uma conta de corretora com 0,03 BTC e 1,5 ETH aparece uma vez com duas posições. Uma carteira pessoal com 0,02 BTC tem extrato independente. Selecionadas e autorizadas ambas, o usuário vê 0,05 BTC e 1,5 ETH, sem misturar unidades.

## ARQ-05.32 — Como preservar a precisão das quantidades de criptoativos?

O [ADR-037](../adr/ADR-037.md) já exige strings decimais no Protobuf, Decimal no servidor e NUMERIC no PostgreSQL. A questão é quantas casas decimais aceitar para uma quantidade e como impedir perda de unidades nas [carteiras](../adr/ADR-050.md).

| Opção | Validação | Consequência |
|---|---|---|
| A · Escala única | Usar o mesmo limite de casas decimais para todos os ativos. | Simplifica a validação, mas pode aceitar frações inválidas ou excluir ativos com escala maior. |
| B · Escala por ativo | Validar quantidades e taxas na unidade do ativo correspondente, com escala registrada no catálogo. | Preserva as frações admitidas por cada ativo. Exige conferir a escala e tratar dados incompatíveis. |

### Decisão aprovada · [ADR-051](../adr/ADR-051.md)

**Opção B.** Registrar a escala validada por [ativo](../adr/ADR-049.md). No servidor, exigir múltiplos exatos da unidade mínima. Aceitar zeros excedentes sem alterar o valor. Encaminhar frações incompatíveis ou escala desconhecida para revisão antes de efetivar a movimentação. Preservar o histórico quando a configuração mudar.

Validar cada taxa na unidade do ativo que a paga. Separar a precisão da quantidade, do preço unitário, dos cálculos intermediários e do valor monetário liquidado. Somar quantidades exatas do mesmo ativo antes de formatar a exibição. Permitir consultar o valor integral de posições pequenas. Aplicar a [MD-06](../data-model/06-precisao.md). Os limites numéricos permanecem pendentes de dimensionamento.

Por exemplo, para um ativo de oito casas, 0,00000003 menos uma taxa de 0,00000001 deixa 0,00000002. Uma entrada de 0,000000010 é válida. Já 0,000000001 requer revisão, pois seria inferior à unidade mínima. Para um ativo de dezoito casas, 0,000000000000000001 representa uma unidade mínima válida.

## ARQ-05.33 — Como registrar compras, vendas e trocas entre criptoativos?

A [FEATURE 32](../features/FEATURE-32.md) registra manualmente operações realizadas fora do MyFinance. A escolha define como relacionar o que saiu, o que entrou e as taxas de uma negociação.

| Opção | Representação | Consequência |
|---|---|---|
| A · Registros separados | Registrar saída e entrada como operações distintas e vinculá-las na conciliação. | Facilita receber dados em momentos diferentes, mas exige resolver vínculos incompletos e evitar duplicidades. |
| B · Operação composta | Reunir as duas pontas e as taxas sob a mesma identidade de negócio. | Facilita conferir os valores líquidos e rastrear a troca. Exige distinguir valores brutos, líquidos e taxas já descontadas. |

### Decisão aprovada · [ADR-052](../adr/ADR-052.md)

**Opção B.** Reutilizar a [operação financeira](../adr/ADR-015.md) com quantidades, unidades, contas ou carteiras, datas e referências de origem por ponta. Preservar a [precisão de cada ativo](../adr/ADR-051.md) e discriminar [taxas](../adr/ADR-038.md) sem descontá-las duas vezes. Vincular movimentos já importados em vez de repetir o efeito. Manter as datas de liquidação efetivas quando forem distintas. Registrar o preço unitário quando conhecido. Se a taxa for paga em um terceiro ativo, atualizar também essa posição. Aplicar [idempotência](../adr/ADR-044.md) e [reversões vinculadas](../adr/ADR-024.md).

Na compra, associar a saída monetária à entrada do ativo. Na venda, associar a saída do ativo ao recebimento líquido. Em uma troca direta, registrar os dois ativos sem criar uma movimentação bancária pela avaliação em reais. O [ADR-055](../adr/ADR-055.md) define a representação das partidas no livro.

### Exemplo hipotético · Taxa retida na troca

O usuário entrega 0,01 BTC por 0,200 ETH brutos. A corretora retém 0,001 ETH e credita 0,199 ETH. Se o extrato já mostrar 0,199 ETH líquidos, a taxa explica a diferença e não reduz novamente a entrada. O caixa em reais permanece inalterado.

## ARQ-05.34 — Como acompanhar transferências próprias e taxas de rede?

Aplicar o [trânsito seletivo](../adr/ADR-039.md) a carteiras próprias do mesmo [ativo confirmado](../adr/ADR-049.md). A decisão trata de como registrar as taxas e resolver diferenças entre o débito e o crédito.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Taxas em registros separados | O usuário registra o principal e associa cobranças independentes à transferência. | Facilita registrar cobranças tardias, mas exige conferir manualmente o que já estava incluído no débito. |
| B · Transferência com taxas discriminadas | Reunir principal, cobranças e recebimentos na mesma operação, preservando a unidade, a data e a evidência de cada efeito. | Explica o saldo em trânsito e reduz o risco de descontar a taxa duas vezes. Exige distinguir retenções, cobranças adicionais e diferenças sem explicação. |

### Decisão aprovada · [ADR-053](../adr/ADR-053.md)

**Opção B.** Registrar origem e destino autorizados, rede quando conhecida e referência externa opcional. Se ambas as pontas forem confirmadas juntas na mesma data, registrar a transferência diretamente. Caso contrário, acompanhar o principal enviado e ainda não recebido em trânsito, incluído uma única vez no patrimônio e fora do disponível. Baixar o residual apenas por crédito, devolução ou ajuste comprovado, sem duplicar efeitos ao repetir uma confirmação.

Separar a tarifa da corretora e a taxa de rede quando identificadas. Reconhecer apenas o que foi efetivamente cobrado do usuário. Uma cobrança em outro ativo reduz a posição desse ativo. Uma diferença sem comprovação continua em conciliação. Se a identidade do ativo mudar entre redes, solicitar revisão antes de classificar a operação como transferência simples.

### Exemplo hipotético · Taxa incluída no débito

No [exemplo da FEATURE 32](../features/FEATURE-32.md), a origem debita 0,0200 BTC, dos quais 0,0001 BTC são taxa comprovada. Ficam 0,0199 BTC em trânsito até o crédito. Se primeiro chegarem 0,0150 BTC, restam 0,0049 BTC em trânsito. O crédito final zera o trânsito. O principal transferido não gera receita ou despesa.

A [UX-15](../ux/15-transferencia-cripto.md) pergunta o que já foi confirmado, sem presumir recebimento. Exibir apenas os campos aplicáveis. Revisar saída, taxas, crédito comprovado e principal em trânsito antes de registrar. Acrescentar fatos posteriores à operação original.

A [PB-11](../contracts/11-movimentacoes.md) vincula cada confirmação posterior à operação original, com versão esperada e chave de intenção própria. Preservar os efeitos já registrados e acrescentar somente o novo fato comprovado.

## ARQ-05.35 — Como avaliar criptoativos com cotações manuais?

A [FEATURE 32](../features/FEATURE-32.md) prevê entrada manual do preço de cada ativo na V1.0. As duas opções registram fonte, moeda, preço por unidade e instante de referência. A escolha define se o usuário precisa informar o preço na moeda do workspace.

| Opção | Preço manual | Consequência |
|---|---|---|
| A · Direto na moeda do workspace | Para um workspace em BRL, informar o preço em reais. | Simplifica a avaliação. O usuário precisa converter uma referência em dólares antes do cadastro. |
| B · Direto ou em outra moeda fiduciária | Aceitar também uma cotação em outra moeda, como USD, e usar o câmbio elegível para o corte. | Preserva o preço original. Exige verificar validade, origem e data do preço e do câmbio separadamente. |

### Decisão aprovada · [ADR-054](../adr/ADR-054.md)

**Opção B.** Financial prioriza o preço manual direto válido do ativo confirmado. Na ausência dele, utiliza a referência manual em moeda estrangeira indicada para a avaliação e o [câmbio aplicável](../adr/ADR-036.md). Preservar versões, autoria, origem, instante de referência e de conhecimento. Não usar observações posteriores ao corte nem presumir paridade entre stablecoins e moedas fiduciárias.

Para preços manuais, aplicar a [UX-36](../ux/36-cotacoes-manuais.md) por ativo confirmado, rede aplicável, unidade, moeda e finalidade. Uma alteração de vigência não torna atual um preço defasado.

Somar as quantidades autorizadas do mesmo ativo, incluindo o [trânsito](../adr/ADR-053.md) uma só vez. Multiplicar pelo preço unitário e converter quando necessário com [precisão decimal](../adr/ADR-051.md). Identificar referências defasadas. Se faltar preço ou câmbio elegível, mostrar a quantidade e indicar o [subtotal parcial](../adr/ADR-035.md), sem atribuir zero à posição. A avaliação não altera caixa, saldo livre ou liquidações históricas. A [RN-01.03](../business-rules/01-nucleo-financeiro.md) limita a idade do preço de criptoativo a 24 horas na avaliação patrimonial. Validar o câmbio separadamente. Em 27/12/2026, o [ADR-087](../adr/ADR-087.md) substituiu a exclusão inicial da coleta automática na V1.0. Usar preços automáticos elegíveis na ausência de preço manual aplicável.

### Exemplo hipotético

Com 0,05 BTC, preço manual de US$ 80.000 por BTC e câmbio elegível de R$ 5,00 por dólar, a posição vale US$ 4.000 ou R$ 20.000. Sem câmbio elegível, manter a avaliação em dólares e sinalizar a ausência de conversão em reais.

## ARQ-05.36 — Como integrar quantidades de criptoativos ao livro financeiro?

As duas alternativas preservam o [livro lógico por workspace](../adr/ADR-014.md), a [reconstrução por partidas](../adr/ADR-016.md) e o [balanceamento por moeda](../adr/ADR-030.md). A decisão define onde representar as unidades dos ativos da [FEATURE 32](../features/FEATURE-32.md).

| Opção | Representação | Consequência |
|---|---|---|
| A · Partidas generalizadas | Estender a estrutura comum para aceitar unidades monetárias e criptoativos, com balanceamento independente por unidade. | Uniformiza a consulta, mas exige revisar as regras e os contratos que hoje pressupõem uma moeda em cada partida. |
| B · Partidas auxiliares de quantidade | Manter as partidas monetárias e vincular partidas de quantidade por ativo à mesma operação no domínio Financial. | Preserva os contratos monetários. Exige validar a correspondência entre os efeitos monetários e as quantidades. |

### Decisão aprovada · [ADR-055](../adr/ADR-055.md)

**Opção B.** Dentro do mesmo livro lógico, reconstruir a posição de cada carteira pelas partidas de quantidade válidas. Balancear por identidade de ativo com contrapartidas identificadas. Manter os saldos bancários nas partidas monetárias. Registrar atomicamente os efeitos de cada fato confirmado com [idempotência](../adr/ADR-044.md), preservando datas distintas de liquidação. Vincular movimentos importados sem repetir seus efeitos.

A [PB-38](../contracts/38-abertura-cripto.md) exige confirmar se a compra anterior já estava incluída na abertura. Nesse caso, deduzir da abertura a quantidade líquida uma única vez. Se omitida, preservar a abertura. Exibir os efeitos monetários e de posição e gravá-los atomicamente após confirmação.

A [UX-14](../ux/14-criptoativos.md) abre a consulta por ativo confirmado, com expansão por carteira. Permitir alternar para a visão por local de guarda mantendo seleção, corte e versões da [PB-10](../contracts/10-carteira.md). Exibir o trânsito separado do disponível e incluí-lo uma única vez no consolidado autorizado.

A [PB-10](../contracts/10-carteira.md) entrega o resumo e a primeira página juntos. Manter o mesmo corte e as mesmas versões de posições, preços e câmbio nas páginas seguintes. Revalidar todo o escopo autorizado a cada consulta. Atualizar a carteira inicia outra avaliação.

Na consolidação autorizada, somar os ativos e passivos monetários elegíveis pelos respectivos sinais e incorporar a [avaliação das posições](../adr/ADR-054.md) uma vez. Excluir contrapartidas técnicas e evitar somar custo de aquisição e valor de mercado da mesma posição. Incluir o [trânsito](../adr/ADR-053.md) uma vez. Evidenciar avaliações incompletas. Uma troca direta entre ativos não cria caixa fictício, e uma atualização de cotação não cria partidas.

A [MD-07](../data-model/07-criptoativos.md) mantém a quantidade atual por workspace, carteira e ativo em financial.crypto_positions, atualizada na mesma transação das partidas auxiliares. As partidas são a fonte oficial para reconstrução e consultas históricas. Uma nova cotação altera apenas a avaliação.

### Exemplo hipotético · Compra sem taxas

Com R$ 10.000 no banco, o usuário adquire 0,01 BTC por R$ 4.000. Após a liquidação, há R$ 6.000 no banco e 0,01 BTC na carteira. A R$ 400.000 por BTC, o patrimônio soma R$ 10.000. Se a cotação passar a R$ 450.000, o patrimônio passa a R$ 10.500. O saldo bancário permanece em R$ 6.000, sem nova movimentação.

## Diretrizes de entrada

**Pontos já discutidos**

- Precisão monetária.
- Decimal no Python.
- NUMERIC no PostgreSQL.
- Multimoedas nativas.
- Integridade transacional.
- Transferências sem duplicação de receita ou despesa.
- Pagamento de fatura sem duplicação de despesa.
- Saldo inicial sem reconhecimento indevido de receita.
- Lançamentos previstos e realizados.
- Competência, vencimento e efetivação.
- Estornos e reversões.
- Conciliação.
- Idempotência.
- Histórico.
- Controle de concorrência.
- Contas próprias e compromissos.
- Separação entre recursos disponíveis e comprometidos.
- Limite de crédito não representa recursos próprios.
- Valores históricos liquidados devem ser preservados.
- Simulações não alteram a realidade financeira.

## Pauta original · 29 questões

A numeração indica a ordem de análise. Nenhum item desta lista foi aprovado por antecipação.

1. Partidas dobradas versus modelo simplificado.
2. Ledger financeiro.
3. Estrutura de transações e lançamentos internos.
4. Fonte oficial dos saldos.
5. Saldos calculados ou materializados.
6. Controle de saldos históricos.
7. Regime de caixa e competência.
8. Data de lançamento, competência, vencimento e liquidação.
9. Estados das transações financeiras.
10. Operações retroativas.
11. Correções, estornos e reversões.
12. Conciliação.
13. Recorrências.
14. Parcelamentos.
15. Cartões de crédito e faturas.
16. Pagamentos parciais.
17. Multimoedas.
18. Precisão, escala e arredondamento.
19. Tarifas, impostos, descontos e juros.
20. Transferências.
21. Reservas virtuais.
22. Saldo livre e comprometido.
23. Fechamento ou bloqueio de períodos, se necessário.
24. Soft delete versus imutabilidade financeira.
25. Idempotência e concorrência.
26. Integração com orçamento, planejamento e projetos.
27. Integração com IA sem delegar cálculos ao LLM.
28. Extensibilidade para investimentos e financiamentos futuros.
29. Datas civis, fusos horários e localização.
