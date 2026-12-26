# FEATURE 32 — CARTEIRA DE CRIPTOATIVOS

**Proposta · versão de entrega em decisão** · v0.1 · 26/12/2026 · [Catálogo](INDEX.md)

## Objetivo confirmado

Permitir que o usuário controle suas criptomoedas no MyFinance. O proprietário solicitou incluir essa necessidade antes do encerramento da [ARQ-05](../architecture/ARQ-05-financial.md). O escopo abaixo aguarda validação.

## Alternativas

| Opção | Entrega | Consequência |
|---|---|---|
| A · Junto com investimentos | Refinar o controle de criptoativos ao retomar a [FEATURE 11](FEATURE-11.md). | Permite desenhar as posições de diferentes ativos em conjunto, mas adia o controle de criptomoedas. |
| B · Controle patrimonial na V1.0 | Oferecer acompanhamento manual independente, com fundamentos reutilizáveis pela FEATURE 11. | Antecipa o benefício e exige tratar precisão por ativo, transferências, taxas e avaliação patrimonial nesta versão. |

**Recomendação para validação — opção B.** A carteira proposta é de acompanhamento. O usuário movimenta os ativos fora do MyFinance. Custódia, chaves privadas, frases de recuperação, assinatura de transações, negociação e saques ficam fora desta proposta.

## Experiência proposta para a opção B

- Cadastrar locais de guarda, como uma corretora e uma carteira pessoal. Registrar saldo inicial por ativo sem criar receita. Permitir custo de aquisição desconhecido e indicá-lo como tal.
- Registrar manualmente compras, vendas, trocas entre ativos, entradas, saídas e transferências próprias. Distinguir quantidade, preço, moeda de liquidação e taxa, inclusive quando paga em outro ativo.
- Consultar extrato, quantidade por carteira e posição consolidada por ativo. Registrar preço manual com fonte, moeda e instante de referência. Exibir valor estimado na moeda do workspace e destacar preços ausentes ou defasados. Não tratar posição sem preço como patrimônio zero.
- Vincular compras e vendas às movimentações da conta financeira, inclusive às já importadas, sem duplicar o caixa. Separar avaliação patrimonial de [saldo livre](../adr/ADR-041.md). Uma variação de preço não constitui entrada ou saída de dinheiro.

## Exemplo de conferência

O usuário tem 0,0500 BTC na corretora e saldo zero na carteira pessoal. A corretora debita 0,0200 BTC no total, incluindo 0,0001 BTC de taxa. A carteira recebe 0,0199 BTC.

| Posição | Antes | Depois |
|---|---:|---:|
| Corretora | 0,0500 BTC | 0,0300 BTC |
| Carteira pessoal | 0,0000 BTC | 0,0199 BTC |
| Total próprio | 0,0500 BTC | 0,0499 BTC |

Somente a taxa reduz a quantidade consolidada. A transferência não gera receita nem despesa pelo principal. Se a chegada ainda não foi confirmada, identificar o valor em trânsito conforme o [ADR-039](../adr/ADR-039.md).

## Impacto arquitetural a validar

- Identificar o ativo por cadastro próprio, distinguindo rede e contrato quando aplicáveis. Evitar identificar tokens apenas pelo símbolo ou enquadrá-los automaticamente no catálogo ISO 4217 da [FEATURE 29](FEATURE-29.md).
- Separar precisão da quantidade, do preço e da moeda de liquidação, conforme o [ADR-037](../adr/ADR-037.md). Preservar valores históricos. Definir como reconciliar quantidades por ativo com os lançamentos monetários do [ADR-030](../adr/ADR-030.md).
- Preservar os contratos de Financial, a rastreabilidade e os vínculos do [ADR-047](../adr/ADR-047.md). Aplicar permissões de workspace e carteira aos registros e totais. Manter cálculos no motor e exigir validação do servidor e confirmação de propostas da IA.
- A opção B antecipa parte da modelagem de posições e preços que o ADR-047 reservou para o futuro. Se aprovada, documentar a extensão específica antes do encerramento da ARQ-05, preservando o adiamento da FEATURE 11.

Cotações automáticas, sincronização de corretoras ou endereços públicos, rentabilidade, staking e apuração tributária ficam para avaliação futura. Nenhum provedor ou serviço adicional foi escolhido.
