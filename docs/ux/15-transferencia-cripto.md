# UX-15 — Registro de transferências entre carteiras

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Como registrar uma transferência entre carteiras próprias quando a saída já ocorreu e o crédito pode estar pendente? Em ambos os caminhos, a [FEATURE 32](../features/FEATURE-32.md) acompanha fatos externos sem enviar ativos ou solicitar chaves privadas.

| Opção | Experiência | Benefício e risco |
|---|---|---|
| A · Formulário único | Informar débito, taxas e situação do recebimento no mesmo formulário. | Facilita a digitação de operações completas. Exige atenção para distinguir valores esperados de recebidos. |
| B · Registro guiado | Perguntar o que já foi confirmado e mostrar os campos correspondentes. | Evita registrar um crédito por engano. Acrescenta uma escolha quando ambas as pontas já foram confirmadas. |

![Duas formas de registrar a saída de bitcoin com taxa incluída e crédito pendente](15-transferencia-cripto.png)

**Opção B aprovada em 31/12/2026.** Na [ilustração](15-transferencia-cripto.svg), o usuário já escolheu “Só a saída” e indicou que a taxa de 0,0001 BTC integra o débito de 0,0200 BTC. Restam 0,0199 BTC em trânsito. A [consulta consolidada](14-criptoativos.md) inclui esse principal uma vez, separado do disponível.

## Fluxo e contrato aprovados

- Começar sem confirmação presumida. Se houver recebimento, pedir a quantidade e a data efetivas, inclusive em crédito parcial. Permitir rever a escolha pelo teclado antes da confirmação.
- Distinguir taxa incluída, retida no destino ou adicional conforme a [PB-11](../contracts/11-movimentacoes.md). Identificar carteira pagadora, unidade e valor de cada cobrança. Não converter divergência inexplicada em taxa.
- Usar PreviewCryptoTransfer com os dados de RecordCryptoTransfer sem a intenção de escrita. Financial valida acesso e identidade do ativo e calcula os efeitos da saída, das taxas, do crédito e do trânsito na escala do ativo. Mostrar a prévia para confirmação. Revalidar antes da gravação e renovar a revisão se os efeitos mudarem.
- Na retomada, registrar apenas o novo crédito, taxa ou restituição comprovada na operação original. Conferir os casos do [ADR-053](../adr/ADR-053.md), incluindo crédito parcial, repetição de confirmação, taxa em outro ativo e rejeição sem restituição.

**Histórico · 31/12/2026.** Aprovada a opção B. Quando ambas as pontas já estiverem confirmadas, permitir informá-las juntas sem exigir uma segunda sessão.
