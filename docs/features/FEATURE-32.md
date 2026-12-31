# FEATURE 32 — CARTEIRA DE CRIPTOATIVOS

**V1.0 · opção B aprovada · escopo funcional aprovado** · v1.33 · 31/12/2026 · [Catálogo](INDEX.md)

A [UX-26](../ux/26-consultas-cotacoes.md) reserva capacidade para a coleta programada e limita conferências adicionais dentro da cota geral. Sem teto configurado ou sem saldo, reutilizar apenas dados elegíveis já disponíveis e encaminhar casos inconclusivos ao administrador geral.

A [UX-36](../ux/36-cotacoes-manuais.md) exige prévia e confirmação explícita para substituir a referência manual no intervalo escolhido. Preservar os trechos externos, a referência temporal original e as avaliações com corte de conhecimento anterior. Não alterar valores liquidados. Aplicar o fluxo privado da [PB-31](../contracts/31-cotacoes.md).

**Cotações públicas · [PB-31](../contracts/31-cotacoes.md).** Exigir o mesmo ativo, rede aplicável e moeda na validação independente. Sem referência elegível, preservar as quantidades e indicar avaliação parcial.

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Bloquear o arquivamento se houver quantidade diferente de zero em qualquer ativo, mesmo sem cotação, ou movimentação pendente, inclusive em trânsito.

**[PB-23 · Edição por campo](../contracts/23-cadastros.md).** Renomear a carteira preserva os ativos, as posições e as movimentações.

## Objetivo confirmado

Permitir que o usuário controle suas criptomoedas no MyFinance. Em 26/12/2026, o proprietário aprovou a inclusão na V1.0, independente da FEATURE 11. As questões ARQ-05.30 a ARQ-05.36 integram a [revisão do motor financeiro](../architecture/ARQ-05-review.md).

## Alternativas

| Opção | Entrega | Consequência |
|---|---|---|
| A · Junto com investimentos | Refinar o controle de criptoativos ao retomar a [FEATURE 11](FEATURE-11.md). | Permite desenhar as posições de diferentes ativos em conjunto, mas adia o controle de criptomoedas. |
| B · Controle patrimonial na V1.0 | Oferecer acompanhamento manual independente, com fundamentos reutilizáveis pela FEATURE 11. | Antecipa o benefício e exige tratar precisão por ativo, transferências, taxas e avaliação patrimonial nesta versão. |

**Decisão aprovada · opção B.** A carteira mantém registro manual das movimentações e funciona sem custódia. O usuário movimenta os ativos fora do MyFinance. Custódia, chaves privadas, frases de recuperação, assinatura de transações, execução de negociações e saques ficam fora do escopo.

## Escopo funcional da V1.0

- Cadastrar locais de guarda, como uma corretora e uma carteira pessoal. Registrar saldo inicial por ativo sem criar receita. Permitir custo de aquisição desconhecido e indicá-lo como tal.
- Conforme a [PB-38](../contracts/38-abertura-cripto.md), ao registrar uma compra anterior, perguntar se ela já estava incluída na abertura. Mostrar a quantidade inicial ajustada e a posição resultante. Aguardar confirmação e manter o histórico se houver correção.
- Registrar manualmente compras, vendas, trocas entre ativos, entradas, saídas e transferências próprias. Distinguir quantidade, preço, moeda de liquidação e taxa, inclusive quando paga em outro ativo.
- Consultar extrato, quantidade por carteira e posição consolidada por ativo. Aceitar preços manuais e automáticos com fonte, moeda e instante de referência. Exibir valor estimado na moeda do workspace e destacar preços ausentes ou defasados. Não tratar posição sem preço como patrimônio zero.
- Na [explicação do total parcial](../adr/ADR-230.md), limitar o envio à IA externa aos motivos predefinidos, sem contagens, ativos, quantidades ou valores. O servidor apresenta os detalhes autorizados e preserva o valor original quando faltar câmbio.
- Vincular compras e vendas às movimentações da conta financeira, inclusive às já importadas, sem duplicar o caixa. Separar avaliação patrimonial de [saldo livre](../adr/ADR-041.md). Uma variação de preço não constitui entrada ou saída de dinheiro.

## Exemplo de conferência

O usuário tem 0,0500 BTC na corretora e saldo zero na carteira pessoal. A corretora debita 0,0200 BTC no total, incluindo 0,0001 BTC de taxa. A carteira recebe 0,0199 BTC.

| Posição | Antes | Depois |
|---|---:|---:|
| Corretora | 0,0500 BTC | 0,0300 BTC |
| Carteira pessoal | 0,0000 BTC | 0,0199 BTC |
| Total próprio | 0,0500 BTC | 0,0499 BTC |

Somente a taxa reduz a quantidade consolidada. A transferência não gera receita nem despesa pelo principal. Se a chegada ainda não foi confirmada, identificar o valor em trânsito conforme o [ADR-039](../adr/ADR-039.md).

## Identificação aprovada · ARQ-05.30

Na [UX-37](../ux/37-cadastro-cripto.md), sugerir fontes habilitadas pelo catálogo autorizado e exigir confirmação específica do vínculo com o ativo do espaço. Verificar rede, identidade do protocolo e unidade. Permitir concluir sem fonte automática. Não revelar outras carteiras nem inferir identidade pelo símbolo. A [PB-23](../contracts/23-cadastros.md) mantém o cadastro separado da posição inicial e dos movimentos.

Usar o [catálogo compartilhado no workspace](../adr/ADR-049.md), separado das moedas da [FEATURE 29](FEATURE-29.md). Referenciar o mesmo ativo confirmado em diferentes carteiras. Distinguir rede e identificador do protocolo, preservar o histórico por carteira e manter símbolos ambíguos em revisão sem consolidação automática.

## Organização aprovada · ARQ-05.31

Cadastrar [uma carteira por local de guarda](../adr/ADR-050.md), inclusive para contas distintas na mesma corretora. Uma carteira pode reunir vários ativos e redes. As opções de saque não multiplicam o saldo. Manter extrato, permissões, seleção para consolidação e histórico por carteira.

## Precisão aprovada · ARQ-05.32

Validar quantidades e taxas pela [escala do ativo correspondente](../adr/ADR-051.md). Preservar valores históricos e permitir consulta integral mesmo quando o resumo arredondar a exibição. Exigir revisão de frações incompatíveis, sem perda silenciosa de unidades.

Quando uma quantidade digitada ou colada admitir [duas leituras válidas distintas](../adr/ADR-283.md), exigir escolha explícita da quantidade com a unidade do ativo antes de salvar.

## Negociações aprovadas · ARQ-05.33

Registrar cada compra, venda ou troca como [operação composta](../adr/ADR-052.md). Preservar valores brutos e líquidos, quantidades, datas de liquidação e preço unitário quando conhecido. Distinguir taxas já retidas das adicionais, inclusive quando pagas em um terceiro ativo. Vincular movimentações bancárias existentes sem duplicar o caixa.

## Transferências aprovadas · ARQ-05.34

Reunir origem, destino, recebimentos e [taxas discriminadas](../adr/ADR-053.md) em uma operação. Separar as taxas incluídas das adicionais, inclusive em outro ativo. Mostrar o principal em trânsito uma única vez no patrimônio, sem disponibilidade imediata. Manter diferenças sem comprovação em conciliação.

## Avaliação patrimonial aprovada · ARQ-05.35

Aceitar [preços manuais em moedas fiduciárias](../adr/ADR-054.md), com histórico, autoria e conversão cambial pelo motor. Sinalizar referências defasadas e totais parciais. Preservar a quantidade sem preço e o valor na moeda original quando faltar câmbio. Avaliar stablecoins por cotação própria.

## Integração aprovada · ARQ-05.36

- A [MD-07](../data-model/07-criptoativos.md) mantém a quantidade atual por workspace, carteira e ativo em financial.crypto_positions, atualizada na mesma transação das partidas auxiliares. As partidas são a fonte oficial para reconstrução e consultas históricas. Uma nova cotação altera apenas a avaliação.
- Vincular [partidas auxiliares de quantidade](../adr/ADR-055.md) aos efeitos monetários da operação. Balancear por ativo e por moeda separadamente. Consolidar uma única avaliação por posição sem somar seu custo novamente.
- Preservar os contratos de Financial, a rastreabilidade e os vínculos do [ADR-047](../adr/ADR-047.md). Aplicar [permissões de workspace e carteira](../adr/ADR-174.md) aos registros e totais. Manter cálculos no motor e exigir validação do servidor e confirmação de propostas da IA.
- No desktop, se o usuário perder acesso à carteira aberta, [voltar à lista autorizada](../adr/ADR-258.md) sem abrir outro item automaticamente.
- Criar carteiras com titular identificado como [privadas por padrão](../adr/ADR-175.md).
- A inclusão antecipa o acompanhamento de posições e preços exclusivamente para criptoativos. A FEATURE 11 permanece adiada. A aprovação final da ARQ-05 inclui as sete questões de criptoativos.

Sincronização de corretoras ou endereços públicos, rentabilidade, staking e apuração tributária ficam para avaliação futura. Nenhum provedor ou serviço adicional foi escolhido.

## Ampliação aprovada · 27/12/2026

[ADR-087](../adr/ADR-087.md) · ARQ-06.32 — incluir coleta diária configurável de preços de referência na V1.0. Priorizar preços manuais válidos do workspace. Usar preços automáticos elegíveis para ativos identificados quando faltar referência manual aplicável. Preservar histórico, autoria e liquidações anteriores.

A [UX-31](../ux/31-alertas-cripto.md) avalia a última referência válida ao ativar ou alterar a condição de preço, sem nova consulta externa. Incluir igualdade no limite superior ou inferior. Emitir uma vez e só rearmar após referência válida fora da condição. Dados ausentes, pendentes ou defasados não disparam nem rearmam o alerta. Aplicar a [PB-37](../contracts/37-alertas.md) e revalidar o acesso à carteira.

**[Questão 16 aprovada · 30/12/2026](PENDING.md).** Permitir [alertas de preço](FEATURE-24.md) por ativo, moeda e limite. Exibir fonte e horário da referência no aplicativo. A coleta inicialmente diária pode deixar de captar oscilações entre consultas. Os alertas são informativos e não executam negociações.

## Avaliação patrimonial · 30/12/2026

A [RN-01.03](../business-rules/01-nucleo-financeiro.md) limita a idade do preço de criptoativo a 24 horas na avaliação patrimonial. Validar o câmbio separadamente. Informar fonte, data e defasagem. Não usar referências defasadas para disparar alertas ou confirmar liquidações.

## Histórico de cotações · 30/12/2026

A [MD-08](../data-model/08-cotacoes.md) separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações. A prioridade da referência manual válida vale somente no espaço autorizado.

## Consulta da carteira · 30/12/2026

A [UX-14](../ux/14-criptoativos.md) abre a consulta por ativo confirmado, com expansão por carteira. Permitir alternar para a visão por local de guarda mantendo seleção, corte e versões da [PB-10](../contracts/10-carteira.md). Exibir o trânsito separado do disponível e incluí-lo uma única vez no consolidado autorizado.

A [PB-10](../contracts/10-carteira.md) entrega o resumo e a primeira página juntos. Manter o mesmo corte e as mesmas versões de posições, preços e câmbio nas páginas seguintes. Revalidar todo o escopo autorizado a cada consulta. Atualizar a carteira inicia outra avaliação. Exibir o subtotal parcial quando houver posições sem avaliação e preservar as quantidades sem preço.

## Confirmações posteriores · 30/12/2026

A [UX-15](../ux/15-transferencia-cripto.md) pergunta o que já foi confirmado, sem presumir recebimento. Exibir apenas os campos aplicáveis. Revisar saída, taxas, crédito comprovado e principal em trânsito antes de registrar. Acrescentar fatos posteriores à operação original.

A [PB-11](../contracts/11-movimentacoes.md) vincula cada confirmação posterior à operação original, com versão esperada e chave de intenção própria. Preservar os efeitos já registrados e acrescentar somente o novo fato comprovado. Créditos parciais e restituições reduzem o trânsito apenas pelo montante comprovado.
