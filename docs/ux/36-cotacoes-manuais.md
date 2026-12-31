# UX-36 — Substituição de cotações manuais

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre conflitos de vigência

Ao cadastrar uma [taxa de câmbio](../features/FEATURE-29.md) ou um [preço de criptoativo](../features/FEATURE-32.md), como agir se já houver uma referência manual ativa para o mesmo intervalo, instrumento, moeda, sentido e finalidade no espaço?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Resolver separadamente | Bloquear a ativação e orientar o usuário a ajustar a vigência anterior antes de tentar novamente. | Simplifica cada alteração. Pode deixar um intervalo temporário sem referência manual. |
| B · Substituir com revisão | Mostrar a vigência atual e a proposta lado a lado. Após confirmação, substituir apenas o trecho coincidente e preservar os demais períodos em uma única gravação. | Evita lacunas entre as alterações. Exige conferir as datas, versões e efeitos antes de salvar. |

**Opção B aprovada em 31/12/2026.** A substituição depende de confirmação explícita do usuário autorizado. Não escolher silenciosamente a entrada mais recente. Se o conflito não puder ser delimitado com segurança, manter a referência vigente e pedir revisão.

## Aplicação aprovada

- Exibir instrumento, rede aplicável, moeda, unidade, fonte, finalidade, instante de referência e vigência. Usar início inclusivo e fim exclusivo. Distinguir vigência de atualidade. Preservar o instante original de cada preço, inclusive nas partes mantidas.
- Financial verifica acesso ao espaço e a cada referência afetada. Apresentar os períodos antes e depois, com efeitos apenas sobre avaliações autorizadas. Revalidar versões na confirmação. Se outro usuário alterar uma referência, renovar a prévia sem sobrescrever a mudança.
- Preservar o histórico da [MD-08](../data-model/08-cotacoes.md) e os [cortes de conhecimento](../adr/ADR-019.md). Não alterar cotações públicas, outros espaços, liquidações, quantidades ou o caixa. Reaplicar as prioridades de [câmbio](../adr/ADR-036.md) e [criptoativos](../adr/ADR-054.md) nas avaliações elegíveis.
- A alteração de vigência não renova o preço nem amplia a [tolerância patrimonial](../business-rules/01-nucleo-financeiro.md). Não emitir alertas retroativos ou baseados em dados defasados.

A [PB-31](../contracts/31-cotacoes.md) separa as chamadas privadas da revisão administrativa de cotações públicas. A [MD-08](../data-model/08-cotacoes.md) mantém as versões dos intervalos.

## Exemplo fictício

Uma referência manual de R$ 5,20 por dólar está ativa das 9h às 17h. O usuário propõe R$ 5,15 das 11h às 13h. Se ambas forem elegíveis, a prévia mostra R$ 5,20 até as 11h, R$ 5,15 das 11h até antes das 13h e R$ 5,20 a partir das 13h até antes das 17h. A avaliação de US$ 100 ao meio-dia passa de R$ 520 para R$ 515 no novo corte de conhecimento. Uma liquidação anterior mantém o valor registrado.
