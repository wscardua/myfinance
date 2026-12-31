# FEATURE 29 — GESTÃO MULTIMOEDAS

**V1.0 · escopo funcional aprovado** · v1.13 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-26](../ux/26-consultas-cotacoes.md) reserva capacidade para a coleta programada e limita conferências adicionais dentro da cota geral. Sem teto configurado ou sem saldo, reutilizar apenas dados elegíveis já disponíveis e encaminhar casos inconclusivos ao administrador geral.

A [UX-36](../ux/36-cotacoes-manuais.md) exige prévia e confirmação explícita para substituir a referência manual no intervalo escolhido. Preservar os trechos externos, a referência temporal original e as avaliações com corte de conhecimento anterior. Não alterar valores liquidados. Aplicar o fluxo privado da [PB-31](../contracts/31-cotacoes.md).

**Cotações públicas · [PB-31](../contracts/31-cotacoes.md).** Validar variações atípicas com referência independente do mesmo par, sentido, finalidade e período. Preservar taxas manuais elegíveis e valores liquidados.

Capacidade estrutural obrigatória desde a primeira versão.

- Cadastro administrativo de moedas.
- Códigos ISO 4217.
- Moeda de referência por workspace. Na [UX-45](../ux/45-moeda-referencia.md), permitir a troca após prévia e confirmação mesmo com cotações ausentes. Exibir subtotal parcial e posições sem conversão ou “Total indisponível” quando nenhuma puder ser avaliada. Preservar a consulta pessoal em outra moeda.
- Contas independentes em diferentes moedas. A [MD-05](../data-model/05-contas.md) mantém saldos distintos por conta e moeda habilitada. Consolidar apenas posições autorizadas e preservar os valores nativos.
- Contas na mesma instituição com moedas diferentes.
- [Agrupamento de subcontas](FEATURE-02.md) na mesma moeda ou em moedas diferentes, em instituições globais ou privadas do workspace. Manter subtotais por moeda apenas para contas autorizadas e incluídas. Aplicar a [consolidação por indicador](../adr/ADR-035.md) e a [contingência cambial](../adr/ADR-036.md) ao exibir um total convertido. Preservar valores liquidados e evitar contar a conta principal novamente.
- Receitas e despesas internacionais.
- Compras em moedas diferentes da moeda da conta.
- Transferências cambiais.
- Taxas manuais.
- Cotações automáticas.
- Histórico cambial.
- Tarifas e impostos.
- Preservação dos valores e das taxas originais.
- Metas e orçamentos em diferentes moedas.
- Consolidação financeira.
- Análise de exposição cambial.
- Simulações cambiais.

**Distinguir**

- Moeda da conta.
- Moeda da operação.
- Moeda de liquidação.
- Moeda de referência.

A alteração da cotação atual não poderá modificar retroativamente
o valor efetivamente liquidado em uma operação histórica.

[Gestão cambial aprovada](../adr/ADR-031.md) · [Questões de refinamento](PENDING.md)

[Catálogo](INDEX.md)

## Decisão aprovada · 27/12/2026

[ADR-087](../adr/ADR-087.md) · ARQ-06.32 — agendamento diário e supervisão administrativa das coletas cambiais já previstas.

## Decisão aprovada · 30/12/2026

[RN-01.02](../business-rules/01-nucleo-financeiro.md) — Manter custo médio móvel por conta e moeda, preservar cada aquisição e consolidar apenas posições autorizadas pela média ponderada. Indicar quando o histórico for insuficiente.

## Avaliação patrimonial · 30/12/2026

A [RN-01.03](../business-rules/01-nucleo-financeiro.md) admite na avaliação patrimonial até uma publicação diária perdida, conforme o calendário do par, apenas para a última taxa direta anterior após esgotar as alternativas vigentes. Informar fonte, data e defasagem. Não usar referências defasadas para disparar alertas ou confirmar liquidações.

## Histórico de cotações · 30/12/2026

A [MD-08](../data-model/08-cotacoes.md) separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações. A prioridade da referência manual válida vale somente no espaço autorizado.
