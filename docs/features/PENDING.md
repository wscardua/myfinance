# Refinamento funcional — Decisões e pendências

**17 aprovadas · etapa 5 encerrada** · v1.20 · 30/12/2026 · [Índice](../INDEX.md)

A [REV-10](../architecture/REVIEW.md) aprova a separação dos escopos de cadastro. A política cambial foi definida na ARQ-05.17.2.

## FEATURE 02 e FEATURE 29 — Contas e moedas

1. Uma conta poderá possuir subcontas para organização dos
   recursos, inclusive na mesma moeda?

   **Opção B aprovada em 29/12/2026.** Subcontas com saldo e extrato próprios, inclusive na mesma moeda. A conta principal apenas consolida.

2. Será possível criar reservas virtuais vinculadas às contas,
   sem movimentar o dinheiro na instituição financeira?

   **Sim, aprovada em 26/12/2026.** Reservas virtuais com controle de cobertura conforme o [ADR-040](../adr/ADR-040.md).

3. As taxas cambiais deverão ser atualizadas automaticamente
   e também aceitar informação manual?

   **Sim, aprovada em 26/12/2026.** Coleta automática e entrada manual autorizada conforme o [ADR-031](../adr/ADR-031.md).

4. O catálogo de instituições deverá possuir instituições
   globais e cadastros personalizados pelo usuário?

   **Opção B aprovada em 29/12/2026.** Permitir instituições globais e privadas do workspace. Cadastrar uma instituição privada não a publica no catálogo global.

### Alternativas avaliadas nas questões 1 e 4

A [FEATURE 02](FEATURE-02.md) admite várias contas por instituição. A [FEATURE 29](FEATURE-29.md) preserva a moeda de cada conta. As opções abaixo mantêm as reservas virtuais já aprovadas.

| Opção | Subcontas | Instituições |
|---|---|---|
| A · Estrutura simples | Contas independentes, sem agrupamento por conta principal. | Apenas catálogo global mantido pela administração. |
| B · Agrupamento e cadastro privado | Permitir agrupar subcontas com saldo e extrato próprios, inclusive na mesma moeda. | Combinar catálogo global com instituições privadas do workspace, sem publicação automática. |

**Decisão aprovada · Opção B para ambas.** Tratar a conta principal do grupo como consolidadora, sem saldo independente nem lançamentos diretos. Somar cada subconta autorizada uma única vez e respeitar as regras de conversão na apresentação consolidada. Para separar dinheiro por finalidade dentro de um saldo único, usar as [reservas virtuais](../adr/ADR-040.md). O agrupamento exige evitar duplicidades e impedir que o total revele subcontas sem permissão. O cadastro privado exige distinguir instituições locais e globais.

### Exemplos de verificação propostos

- Agrupar duas subcontas de R$ 5.000 e R$ 3.000 e outra de US$ 500. Com acesso a todas e todas incluídas, exibir R$ 8.000 e US$ 500 por moeda. Para um total único, aplicar a [conversão por indicador](../adr/ADR-035.md). Uma reserva virtual de R$ 1.000 não aumenta o patrimônio.
- Retirar o acesso à subconta de R$ 3.000. Conferir que o total autorizado em reais passa a R$ 5.000 e que a subconta privada não aparece nos detalhes. Recusar lançamentos diretos na consolidadora.
- Cadastrar uma instituição privada em um workspace. Verificar que ela não aparece na consulta global nem em outro workspace.

## FEATURE 03 e FEATURE 05 — Lançamentos e categorias

5. **Opção B aprovada em 29/12/2026.** Exigir [categoria](FEATURE-05.md) para registrar uma [receita ou despesa manual](FEATURE-03.md) quando os demais dados obrigatórios já estiverem válidos?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Exigir categoria | Solicitar a classificação antes de salvar. | Evita itens sem categoria, mas pode atrasar o registro ou induzir uma escolha imprecisa. |
| B · Permitir classificar depois | Sinalizar como “A classificar” e oferecer filtro e reclassificação individual ou em lote. | Agiliza o registro, mas exige destacar valores ainda sem classificação nos relatórios. |

**Decisão.** Permitir salvar sem categoria e identificar o lançamento como “A classificar”. Oferecer filtro e classificação posterior individual ou em lote. Preservar a natureza de receita ou despesa e a situação de previsto ou realizado. Incluir o valor uma única vez nos totais correspondentes. Classificar depois não cria outra movimentação nem altera o valor liquidado. Preservar as regras de autorização, histórico e confirmação de propostas da IA.

A [classificação inteligente](FEATURE-21.md) pode sugerir uma categoria com base em evidências autorizadas. O servidor revalida as permissões de cada item. O usuário confirma a aplicação ao conjunto selecionado. Aceitar uma sugestão individual não autoriza alterar outros lançamentos. Manter o fluxo manual disponível sem IA externa.

### Exemplos de verificação propostos

- Registrar uma despesa realizada de R$ 80 sem categoria. Conferir o valor em “A classificar” e no total realizado. Ao classificá-la como Transporte, retirar R$ 80 do grupo anterior e atribuir R$ 80 a Transporte, mantendo o total e o saldo.
- Registrar uma receita prevista sem categoria. Classificá-la depois e verificar que continua prevista, sem entrada efetiva em caixa.
- Sugerir uma categoria para dois itens. Aceitar apenas um e conferir que o outro continua em “A classificar”. Revogar o acesso ao segundo e verificar que o servidor impede sua alteração no lote.

## FEATURE 03 e FEATURE 06 — Fornecedores

6. **Opção B aprovada em 30/12/2026.** Como identificar o [fornecedor](FEATURE-06.md) em uma [despesa manual](FEATURE-03.md) quando ele ainda não está cadastrado?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Cadastro obrigatório | Exigir a seleção ou criação de um fornecedor antes de salvar. | Favorece históricos completos, mas pode gerar cadastros genéricos para pequenas despesas. |
| B · Vínculo opcional | Permitir salvar sem fornecedor, informar um nome livre ou vincular um cadastro existente. | Facilita o registro, mas nomes diferentes podem representar o mesmo fornecedor. |

**Decisão.** Permitir registrar uma despesa sem fornecedor, com nome livre ou com vínculo a um cadastro. Sugerir correspondências por nome, abreviações e apelidos entre fornecedores autorizados do workspace. Oferecer criação ou vínculo posterior mediante confirmação, preservando a descrição original. Manter os cadastros privados por workspace. O texto livre não cria cadastro automaticamente, conforme a [REV-10](../architecture/REVIEW.md).

A [classificação inteligente](FEATURE-21.md) pode sugerir fornecedores existentes, criação de novos cadastros e possíveis duplicidades. Confirmar um vínculo individual não autoriza mesclar cadastros. Para mesclar, identificar o cadastro de destino, pedir confirmação explícita e revalidar no servidor as permissões sobre os recursos afetados. Preservar descrições originais, vínculos históricos e permissões. A mesclagem não deduplica despesas nem altera categorias, saldos ou valores liquidados.

### Exemplos de verificação propostos

- Salvar “MERCEARIA CENTRAL LTDA” como nome livre. Vincular depois a “Mercearia Central” e conferir que a descrição original e o valor continuam disponíveis.
- Identificar dois cadastros semelhantes e recusar a mesclagem. Conferir que ambos permanecem separados. Após confirmação autorizada, verificar que cada despesa aparece uma única vez no histórico consolidado, inclusive quando duas compras têm o mesmo valor.
- Cadastrar o mesmo nome em outro espaço. Conferir que o sistema não sugere vínculos entre espaços e impede a mesclagem entre eles.

## FEATURE 07, 08 e 13 — Recorrências de valor variável

7. **Opção B aprovada em 30/12/2026.** Como estimar no [fluxo de caixa](FEATURE-13.md) uma [despesa recorrente](FEATURE-07.md) como a conta de energia, antes de conhecer o [valor da fatura](FEATURE-08.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Estimativa manual | Repetir o valor informado pelo usuário até que ele o ajuste. | É previsível, mas exige manutenção quando o consumo muda. |
| B · Estimativa manual ou histórica | Permitir escolher por série entre o valor manual e a média das três últimas ocorrências liquidadas comparáveis. | Reduz ajustes frequentes, mas a média pode refletir meses atípicos. |

**Decisão.** Escolher por série entre estimativa manual e média aritmética das três últimas ocorrências comparáveis integralmente liquidadas. Atualizar automaticamente as estimativas históricas quando a base mudar. Permitir ajustar uma ocorrência sem alterar a série nem perder o ajuste em recálculos posteriores. Para a média, exigir três ocorrências completas da mesma série e moeda, com acesso autorizado. Se faltar histórico, solicitar uma estimativa manual. O motor financeiro calcula os valores. Quando a fatura chegar, substituir a estimativa pelo compromisso correspondente e projetar apenas o saldo em aberto, conforme [ADR-026](../adr/ADR-026.md) e [ADR-045](../adr/ADR-045.md). A estimativa não gera baixa nem altera o saldo efetivo.

Contar cada ocorrência uma vez, mesmo que ela tenha sido paga em várias baixas. Preservar a [precisão monetária](../adr/ADR-037.md), o histórico liquidado, os compromissos confirmados e as permissões por recurso. Revalidar o acesso também em atualizações em segundo plano. Um valor confirmado para a ocorrência prevalece sobre qualquer estimativa, inclusive manual.

### Exemplos de verificação propostos

- Com três despesas liquidadas de R$ 280, R$ 320 e R$ 300, projetar R$ 300. Ao receber uma fatura de R$ 330 para a próxima ocorrência, substituir integralmente a previsão de R$ 300. Após pagar R$ 100, registrar R$ 100 realizados e projetar R$ 230 em aberto.
- Após a quitação dos R$ 230, usar R$ 320, R$ 300 e R$ 330 para projetar R$ 316,67 na ocorrência seguinte. Preservar uma exceção manual de R$ 350 se já tiver sido informada para essa ocorrência.
- Com apenas duas ocorrências comparáveis autorizadas, solicitar estimativa manual. Não preencher o histórico com zero, projeções ou dados de outra moeda.

## FEATURE 09 e FEATURE 16 — Antecipação de parcelas do cartão

8. **Opção B aprovada em 30/12/2026.** Além de registrar a [antecipação de parcelas](FEATURE-09.md), permitir [simular](FEATURE-16.md) seu efeito antes de alterar o cronograma?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Somente registro | Registrar antecipações totais ou parciais já confirmadas pelo emissor. | Simplifica a V1.0, mas exige comparar as alternativas fora do aplicativo. |
| B · Simulação e registro separados | Comparar o cronograma atual com a antecipação das parcelas selecionadas, considerando o desconto informado e os efeitos nas faturas e no fluxo de caixa. | Ajuda a avaliar a concentração dos pagamentos, mas depende das condições informadas pelo emissor. |

**Decisão.** Permitir selecionar parcelas e informar o desconto oferecido pelo emissor para cada cenário. Comparar o cronograma vigente com a antecipação total ou parcial. Mostrar o total original das parcelas selecionadas, o desconto, o valor após desconto, a economia nominal em valor e percentual e os impactos na fatura atual, nas futuras e no [fluxo de caixa](FEATURE-13.md). Manter a simulação separada do registro efetivo. Somente registrar a antecipação após confirmação do usuário com base nas condições do emissor. Antecipar a cobrança não comprova pagamento, conforme [ADR-027](../adr/ADR-027.md) e [ADR-028](../adr/ADR-028.md).

O servidor valida o acesso ao espaço, à conta de crédito e às parcelas. O motor financeiro calcula os valores com [precisão decimal](../adr/ADR-037.md) e preserva a moeda. O simulador não executa operações bancárias. Ao registrar a antecipação confirmada, revalidar as parcelas e as condições, discriminar o desconto e preservar o cronograma anterior e as liquidações. Uma parcela incluída na fatura entra uma única vez na projeção.

### Exemplos de verificação propostos

- Oito parcelas futuras de R$ 500 totalizam R$ 4.000. Com desconto informado de R$ 180 e sem outros encargos, a antecipação total para a fatura atual acrescentaria R$ 3.820 a essa fatura. A economia nominal seria de 4,5%. As oito cobranças futuras sairiam apenas do cenário simulado.
- Selecionar três dessas parcelas e informar desconto específico de R$ 45. O cenário antecipa R$ 1.455 e mantém as outras cinco nas datas originais. Não reaproveitar o desconto da antecipação total.
- Fechar a simulação e verificar que as faturas reais permanecem intactas. Após registro confirmado, verificar que o novo cronograma não duplica a despesa original nem gera baixa automática.

## FEATURE 12 — Orçamentos recorrentes

9. **Opção B aprovada em 30/12/2026.** No [orçamento recorrente](FEATURE-12.md), permitir que a parte não utilizada do limite de uma categoria aumente o limite do período seguinte?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Renovar o limite | Iniciar cada período com o limite base. | Facilita comparar os períodos, mas exige ajuste manual para acumular uma margem. |
| B · Permitir acúmulo por categoria | Renovar o limite por padrão e permitir que o usuário ative o acúmulo da margem positiva nas categorias que escolher. | Acomoda gastos irregulares, mas exige distinguir a margem acumulada do limite base. |

**Decisão.** Desativar o acúmulo por padrão. Permitir ativá-lo por categoria em orçamentos recorrentes. Para as categorias habilitadas, levar apenas a margem positiva para o período seguinte. Apurar a margem pelas despesas reconhecidas por competência. Mostrar separadamente limite base, margem trazida e limite disponível. Manter excessos visíveis no período de origem. O acúmulo altera apenas o planejamento, sem criar saldo, reserva ou entrada de caixa, conforme o [ADR-045](../adr/ADR-045.md).

O limite do período resulta da soma do limite base com a margem recebida. Deduzir as despesas reconhecidas da categoria para apurar o restante. A margem recebida não altera o limite base dos períodos seguintes. Um excesso não reduz automaticamente o próximo limite. Preservar moeda, precisão decimal e autorização sobre os dados de origem e os totais derivados.

### Exemplos de verificação propostos

- Com limite base de R$ 500 e despesas de R$ 350 em janeiro, fevereiro começa com R$ 650 se o acúmulo estiver ativo e com R$ 500 se estiver desativado.
- Com R$ 650 disponíveis em fevereiro e despesas de R$ 600, transportar apenas R$ 50. Com o mesmo limite base, março começa com R$ 550. Reprocessar fevereiro não soma a margem novamente.
- Com despesas de R$ 700 em vez de R$ 600, exibir excesso de R$ 50 em fevereiro. Março começa com R$ 500. Nenhum cenário altera o saldo bancário, as reservas ou as previsões de caixa por causa do acúmulo.

## FEATURE 14 e FEATURE 15 — Metas e projetos

10. **Opção B aprovada em 30/12/2026.** Permitir que o usuário associe uma [meta financeira](FEATURE-14.md) a um [projeto](FEATURE-15.md) para comparar os recursos reservados com o custo planejado?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Acompanhamento separado | Consultar a meta e o orçamento do projeto em suas próprias telas. | Simplifica a apresentação, mas exige comparar os valores manualmente. |
| B · Vínculo opcional | Exibir no projeto o orçamento, o valor reservado pela meta vinculada e o montante ainda sem cobertura. | Facilita planejar a captação de recursos, mas exige evitar dupla contagem e respeitar a privacidade da meta. |

**Decisão.** Manter metas e projetos independentes quando não houver vínculo. Mostrar a comparação somente a quem tiver acesso aos dados necessários. O vínculo não concede acesso à meta, não movimenta recursos e não permite usar a mesma parcela de uma [reserva](../adr/ADR-040.md) duas vezes.

Distinguir a evolução da meta em relação ao seu valor-alvo da cobertura do projeto em relação ao orçamento. O motor financeiro fornece os valores autorizados. Planning compara os recursos reservados para o projeto com o orçamento na mesma moeda e data de referência, conforme o [ADR-035](../adr/ADR-035.md). Mostrar o valor reservado, a cobertura percentual e o montante ainda necessário. Se o orçamento for zero, não calcular percentual. Evidenciar eventuais insuficiências de cobertura das reservas.

Recalcular os indicadores após mudanças no orçamento ou nas alocações. Preservar os valores históricos e o alvo da meta. As sugestões de replanejamento da IA exigem [validação e confirmação](../adr/ADR-046.md). Revalidar no servidor o acesso ao projeto, à meta e às fontes, inclusive em consultas de indicadores e tarefas em segundo plano. Omitir valores e indicadores derivados que revelem informações privadas.

### Exemplos de verificação propostos

- Viagem orçada em R$ 30.000, meta de R$ 20.000 e reserva integralmente coberta de R$ 18.000 destinada à viagem. A meta está em 90%, a cobertura do projeto em 60% e faltam R$ 12.000.
- Aumentar o orçamento para R$ 36.000. A cobertura passa a 50% e faltam R$ 18.000. A meta permanece em 90%. Repetir o vínculo não aumenta os recursos reservados.
- Compartilhar apenas o projeto. Conferir que o participante sem acesso à meta não vê o valor reservado, a cobertura ou o montante faltante, inclusive em sugestões da IA.

## FEATURE 17 e FEATURE 18 — Reversão de importações

11. **Opção B aprovada em 30/12/2026.** Ao revisar um [lote importado](FEATURE-17.md), como proceder se parte das linhas já tiver [conciliações](FEATURE-18.md) ou outras dependências?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Reversão integral | Bloquear a reversão do lote até resolver todas as dependências. | Simplifica o acompanhamento, mas uma linha pode impedir a correção das demais. |
| B · Reversão seletiva | Exibir uma prévia, permitir selecionar itens independentes e separar os casos que exigem revisão. | Permite corrigir parte do lote, mas exige indicar com clareza o que permaneceu efetivo. |

**Decisão.** Permitir reverter todo o lote quando todos os efeitos forem elegíveis ou selecionar operações independentes. Apresentar os impactos nos saldos por conta e moeda, os vínculos afetados, os impedimentos e o que permanecerá ativo. Exigir confirmação explícita da seleção. O servidor revalida acesso ao workspace e aos recursos, vínculos e períodos fechados na prévia e na execução. Se os impactos mudarem, atualizar a prévia e solicitar nova confirmação. Aplicar [reversões vinculadas](../adr/ADR-024.md) apenas aos efeitos do lote, preservar lançamentos preexistentes e identificar no histórico os itens revertidos e os que permaneceram ativos.

Encaminhar conciliações e outras dependências à revisão. Distinguir o movimento criado pela importação do movimento que já existia e apenas recebeu um vínculo. Preservar as evidências externas originais. Se uma parte de uma operação composta atingir um [período fechado](../adr/ADR-042.md), bloquear a operação inteira, sem impedir a seleção de outras operações independentes.

Registrar lote, linhas, autor, motivo, instante e resultado de cada reversão. Atualizar os saldos no motor financeiro, [reprocessar indicadores afetados](../adr/ADR-023.md) e sinalizar cálculos pendentes. [Repetir a mesma confirmação](../adr/ADR-044.md) após falha de comunicação não pode duplicar efeitos.

### Exemplos de verificação propostos

- Em um lote de 100 linhas, com 80 independentes, 15 conciliadas e 5 com outras dependências, selecionar 30 das independentes. Conferir 30 reversões e 70 linhas preservadas, incluindo as 20 que exigem revisão.
- Verificar que uma linha conciliada com despesa manual preexistente não gera reversão da despesa. Bloquear as duas pontas de uma transferência quando uma delas estiver em período fechado.
- Reverter um lote integralmente elegível. Repetir a solicitação e conferir que os saldos, os indicadores e o histórico não registram uma segunda reversão.

## FEATURE 19 e FEATURE 21 — Classificação por item do comprovante

12. **Opção B aprovada em 30/12/2026.** Ao ler um [comprovante](FEATURE-19.md) com produtos de categorias diferentes, como oferecer a [classificação inteligente](FEATURE-21.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Uma sugestão por compra | Sugerir uma categoria para o total e permitir divisão manual. | Exige menos revisão, mas o usuário precisa separar compras mistas. |
| B · Sugestões por item | Sugerir categorias para os itens identificados e agrupá-los em uma única compra com divisão por categoria. | Detalha os gastos, mas exige conferir itens, descontos e divergências. |

**Decisão.** Sugerir uma categoria para cada item identificado e agrupar os itens por categoria na prévia da compra. Permitir corrigir as sugestões ou usar uma categoria única. O motor financeiro verifica se a soma da divisão coincide com o total após descontos e acréscimos. Resolver [leituras incertas](../adr/ADR-123.md) que afetem a divisão antes de aplicá-la. Exigir confirmação e preservar uma única [movimentação](FEATURE-03.md), inclusive quando já existir um lançamento correspondente.

Revalidar no servidor o acesso ao workspace, ao comprovante, aos dados derivados e ao lançamento. Preservar a leitura original e as correções. Se o total divergir, mostrar a diferença e aguardar revisão antes de aplicar a divisão. O motor financeiro usa [precisão decimal e a moeda da compra](../adr/ADR-037.md). A [confirmação da proposta financeira](../adr/ADR-046.md) é independente da revisão do OCR.

Quando houver uma compra correspondente, associar o comprovante ao registro confirmado pelo usuário e preservar os valores liquidados. Resolver correspondências ambíguas antes de registrar. Usar apenas correções autorizadas no [aprendizado pessoal](../adr/ADR-108.md), respeitando as [restrições de compras compartilhadas](../adr/ADR-110.md). Corrigir um item não cria automaticamente uma regra permanente.

### Exemplos de verificação propostos

- Agrupar arroz de R$ 30 e carne de R$ 80 em Alimentação. Somar Limpeza de R$ 10, Higiene pessoal de R$ 25 e Animais de estimação de R$ 55. Conferir quatro categorias e uma movimentação de R$ 200.
- Aplicar desconto de R$ 5 identificado na carne e acréscimo de R$ 2 identificado no detergente. Conferir Alimentação de R$ 105, Limpeza de R$ 12 e total de R$ 197. Se o comprovante indicar R$ 198, revisar a divergência de R$ 1 antes de aplicar a divisão.
- Vincular a nota a um lançamento existente e repetir a confirmação. Conferir que o saldo não sofre novo débito. Escolher categoria única e verificar que a divisão sugerida não é somada ao total.

## FEATURE 20 e FEATURE 22 — Vários lançamentos em uma mensagem

13. **Opção B aprovada em 30/12/2026.** Quando o [assistente](FEATURE-22.md) identificar várias operações em uma [mensagem](FEATURE-20.md), como o usuário deverá confirmá-las?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Confirmação individual | Revisar e confirmar cada operação separadamente. | Facilita a conferência isolada, mas repete etapas em mensagens longas. |
| B · Seleção na prévia | Exibir uma prévia por operação e permitir confirmar juntas as operações independentes selecionadas. | Reduz etapas, mas exige identificar claramente o que será registrado e o que ainda depende de esclarecimento. |

**Decisão.** Apresentar as operações em uma prévia consolidada. Permitir editar, desmarcar, cancelar ou confirmar um ou mais itens independentes. Solicitar esclarecimento sobre dados ambíguos. Manter operações ambíguas fora da confirmação até esclarecer os dados. Preservar as duas pontas de uma transferência como uma única operação. Exigir [confirmação explícita das versões selecionadas](../adr/ADR-046.md), revalidar cada recurso no servidor e [evitar duplicidades](../adr/ADR-044.md) em reenvios.

Mostrar descrição, natureza, valor, moeda, data e contas ou cartões de cada operação. O motor financeiro recalcula a quantidade e o impacto líquido dos itens selecionados após cada alteração, separando moedas e previsões de valores efetivos. Informar quantas operações serão confirmadas. Preservar a [privacidade ativa](../adr/ADR-275.md) e exigir que a prévia completa da seleção esteja aberta e atual.

O servidor revalida as permissões e os efeitos da seleção antes de executar. Mudanças nos efeitos exigem nova prévia e confirmação. A confirmação anterior não abrange itens desmarcados ou esclarecidos depois. Identificar o resultado por operação e preservar a rastreabilidade de cada versão.

### Exemplos de verificação propostos

- Na mesma conta em reais, selecionar despesas de R$ 150, R$ 80 e R$ 35 e uma receita de R$ 500. Conferir quatro operações e impacto líquido de +R$ 235. Desmarcar a receita e conferir três operações e impacto de −R$ 265.
- Deixar a conta da receita ambígua. Confirmar as despesas independentes e esclarecer a receita depois. Verificar que a receita exige nova confirmação e que repetir a solicitação original não duplica as despesas.
- Revogar o acesso à conta de destino de uma transferência após a prévia. Conferir que o servidor impede a execução das duas pontas.

## FEATURE 27 — Saúde financeira

14. **Opção B aprovada em 30/12/2026.** A [saúde financeira](FEATURE-27.md) deve incluir um índice geral na V1.0?

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Indicadores separados | Mostrar evolução, critérios e recomendações por dimensão. | Facilita interpretar cada dimensão, mas exige avaliar vários indicadores para acompanhar a evolução geral. |
| B · Indicadores e índice geral | Acrescentar uma nota de 0 a 100, com evolução e explicação da contribuição de cada dimensão. | Facilita acompanhar tendências, mas uma nota pode ocultar dados ausentes ou fragilidades específicas. |

**Decisão.** Incluir na V1.0 os indicadores individuais e um índice geral de 0 a 100. Mostrar o índice somente quando os dados autorizados forem suficientes. Manter os indicadores disponíveis separadamente e explicar as limitações. O índice é informativo, sem finalidade de avaliação de crédito. A questão 14 remeteu a fórmula, os pesos e a cobertura à etapa 6. A [RN-03.01](../business-rules/03-inteligencia-artificial.md) aprovou a agregação ponderada, os pesos e a cobertura mínima em 30/12/2026. Na mesma data, a RN-03.02 definiu as seis escalas e a janela móvel de três meses completos. Manter o [versionamento do método](../architecture/REVIEW.md).

O motor financeiro calcula a pontuação. Analytics apresenta o histórico, os critérios e os fatores que reduziram a nota. A IA pode explicar os resultados e sugerir melhorias personalizadas. O [simulador](FEATURE-16.md) permite avaliar cenários sem alterar o histórico observado. Os valores numéricos apresentados durante a discussão foram ilustrativos.

### Exemplos de verificação propostos

- Com dados insuficientes, manter as dimensões válidas e explicar a indisponibilidade da nota geral sem atribuir zero a informações ausentes.
- Simular uma redução de gastos e verificar que o resultado hipotético não substitui a nota observada nem altera lançamentos.
- Revalidar as permissões após uma revogação. Impedir que a pontuação, o histórico ou a explicação revelem dados restritos. Manter os cálculos disponíveis sem IA externa.

## FEATURE 23 e FEATURE 24 — Resumo periódico de comportamento e alertas

15. **Opção B aprovada em 30/12/2026.** Além dos [alertas pontuais](FEATURE-24.md), oferecer um resumo periódico das [mudanças de comportamento](FEATURE-23.md) e pendências financeiras?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Consulta sob demanda | Manter os alertas pontuais e permitir consultar análises quando o usuário quiser. | Evita novos avisos, mas depende da iniciativa do usuário para acompanhar tendências. |
| B · Resumo opcional | Permitir ativar um resumo semanal ou mensal no aplicativo, por usuário e espaço. | Reúne tendências e pendências, mas pode repetir alertas ou gerar ruído. |

**Decisão.** Permitir que cada usuário ative, altere a frequência ou desative o resumo automático no aplicativo para cada espaço. Oferecer periodicidade semanal ou mensal. Agrupar mudanças relevantes de gastos, desvios de orçamento e próximos vencimentos. Evitar repetir avisos sem novidade. Preservar os alertas urgentes, as preferências de privacidade e os limites do aprendizado pessoal. Comparar somente períodos com dados suficientes e autorizados.

Quando houver evidência suficiente, incluir evolução de metas, possíveis assinaturas sobrepostas e variação do [índice de saúde financeira](FEATURE-27.md). Identificar o período e a base de comparação. Uma possível sobreposição deve ser apresentada como hipótese a conferir. O motor financeiro calcula os valores. Analytics fornece os indicadores. A [IA](FEATURE-22.md) interpreta resultados e sugere ações, sem executar mudanças. Manter os dados determinísticos disponíveis quando a IA externa estiver indisponível.

Automation agenda o resumo e evita duplicidade por ocorrência conforme o [ADR-163](../adr/ADR-163.md). Revalidar no servidor a configuração, o destinatário e as permissões de cada recurso na geração e na entrega. Revalidar o acesso ao abrir o resumo. Respeitar a [retomada de automações](../adr/ADR-213.md) após reativação do espaço. Um alerta urgente segue sua regra própria, sem aguardar o próximo resumo.

### Exemplos de verificação propostos

- Ativar o resumo semanal no espaço pessoal e o mensal em outro espaço. Desativar apenas o semanal. Conferir que a configuração mensal e os alertas urgentes permanecem ativos.
- Reprocessar a mesma ocorrência e verificar que não há segundo envio. Revogar o acesso a uma conta antes da entrega e conferir que valores, totais e recomendações não revelam a conta.
- Com períodos incomparáveis, omitir a variação percentual e indicar a limitação. Sem IA externa, preservar os vencimentos e indicadores autorizados disponíveis.

## FEATURE 24 e FEATURE 32 — Alertas de preço de criptoativos

16. **Opção B aprovada em 30/12/2026.** Permitir que o usuário defina alertas de preço para ativos da [carteira de criptoativos](FEATURE-32.md)?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Consulta na carteira | Mostrar as referências de preço na carteira sem avisos por limite. | Mantém o fluxo simples, mas exige consulta manual. |
| B · Alertas opcionais | Permitir escolher ativo, moeda e limite superior ou inferior. Avaliar a regra a cada nova cotação válida. | Facilita o acompanhamento, mas oscilações entre duas coletas podem passar despercebidas. |

**Decisão.** Permitir ao usuário escolher ativo, moeda de referência e condição “acima de” ou “abaixo de” um limite. Usar as [cotações já previstas](../adr/ADR-087.md), inicialmente diárias. Informar fonte e horário no aplicativo. Ignorar referências ausentes ou defasadas e evitar repetir o aviso enquanto a condição persistir. Manter o alerta informativo, sem negociação automática ou promessa de acompanhamento em tempo real.

O motor financeiro compara os valores com precisão decimal, respeitando a prioridade das referências manuais válidas do espaço e a elegibilidade do câmbio. Na falta de preço ou conversão válida, não emitir aviso nem considerar que a condição deixou de ser atendida. Uma nova cotação válida fora da condição permite novo aviso quando o limite voltar a ser ultrapassado. Não usar a recuperação de cotações históricas para emitir alertas como se fossem atuais.

Revalidar o acesso ao espaço, à carteira e aos recursos na avaliação, entrega e consulta. Respeitar a [privacidade no aplicativo](../adr/ADR-276.md) e manter as [notificações nativas](../adr/ADR-277.md) sem dados financeiros. Nenhum alerta altera posições, saldos ou liquidações.

### Exemplos de verificação propostos

- Para “acima de 100”, observar 99, 100, 101, 103, 98 e 102 na mesma moeda. Emitir avisos apenas em 101 e 102. Reprocessar a última cotação não duplica o aviso.
- Para “abaixo de 50”, observar 49, uma referência defasada e depois 48. O aviso em 49 permanece único. Uma cotação sem câmbio válido também não reinicia a condição.
- Revogar o acesso à carteira entre avaliação e entrega. Verificar que o aviso não revela dados da carteira.

## FEATURE 24 e FEATURE 28 — Vencimentos e renovações de documentos

17. **Opção B aprovada em 30/12/2026.** Como oferecer [lembretes](FEATURE-24.md) quando um [documento](FEATURE-28.md) contém uma data de vencimento ou renovação?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Configuração manual | O usuário informa o evento, a data e a antecedência. | Mantém o controle direto, mas exige localizar e digitar cada prazo. |
| B · Sugestão com confirmação | Além do cadastro manual, sugerir o evento e a data com acesso ao trecho original. O usuário revisa a data, escolhe a antecedência e confirma. | Reduz digitação, mas requer distinguir datas com finalidades diferentes e revisar leituras incertas. |

**Decisão.** Manter o cadastro manual e permitir que a IA identifique vários eventos no mesmo documento. Apresentar cada evento, sua data e o trecho original correspondente. Permitir definir a antecedência de cada lembrete. Respeitar os [perfis documentais](../ai/PROFILES.md) e a [revisão de OCR](../adr/ADR-123.md). Permitir editar ou descartar a sugestão. Agendar somente após confirmação e revalidar o acesso ao documento antes de notificar. O lembrete não executa pagamentos ou renovações.

A confirmação da leitura de uma data não agenda o lembrete. Registrar somente os eventos escolhidos e confirmados pelo usuário. Revalidar a versão da fonte e as permissões do workspace, do documento e dos trechos derivados, inclusive em segundo plano. Aplicar as regras de [notificação privada](../adr/ADR-277.md) e de [retomada de automações](../adr/ADR-213.md).

### Exemplos de verificação propostos

- Um contrato contém datas diferentes para reajuste e renovação. Exibir o trecho de cada uma. Confirmar apenas o reajuste com antecedência de 30 dias e descartar a renovação. Conferir que existe somente um lembrete. A antecedência é ilustrativa.
- Com um dígito ilegível na data de renovação, manter esse evento pendente de revisão. Permitir configurar os eventos independentes já validados.
- Revogar acesso após o agendamento. Verificar que a entrega não revela a existência do documento, o prazo ou o trecho.

[Revisão das funcionalidades da V1.0](REVIEW.md)
