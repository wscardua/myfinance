# MD-06 — Precisão decimal na persistência

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

O [ADR-037](../adr/ADR-037.md) estabelece strings decimais no Protobuf, Decimal no motor Financial e NUMERIC no PostgreSQL. O motor valida finitude, magnitude e escala antes da gravação. A [ARQ-05.18](../architecture/ARQ-05-financial.md) preserva liquidações e exige arredondamento explícito apenas nos pontos previstos. O [ADR-051](../adr/ADR-051.md) define a unidade mínima por criptoativo.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Escala fixa por categoria | Declarar NUMERIC com precisão e escala específicas para cada categoria de coluna. Validar a entrada antes da conversão. | Facilita identificar limites no esquema. Se uma escrita ignorar a validação, a conversão para a escala da coluna pode arredondar o valor. |
| B · Escala por unidade e finalidade | Usar NUMERIC sem escala fixa na coluna e restrições explícitas para validar o valor exato segundo a política aplicável. | Permite rejeitar frações indevidas e preservar taxas detalhadas. Exige versionar as regras e verificar todos os caminhos de escrita. |

## Decisão aprovada · 30/12/2026

**Opção B.** Usar NUMERIC sem escala fixa na coluna. Validar no motor financeiro e no PostgreSQL com limites explícitos por moeda, ativo e finalidade. Excluir float e double dos cálculos financeiros. Recusar valores fora da política antes de contabilizar. Em importações, preservar a evidência e encaminhar a divergência para revisão. Não substituir valores inválidos por zero.

| Campo ou finalidade | Regra aprovada |
|---|---|
| [Partidas](04-lancamentos.md) e [saldos](05-contas.md) | Exigir múltiplo exato da unidade monetária aplicável. Preservar o sinal permitido por campo e prever maior capacidade para somas. |
| Câmbio e preço unitário | Validar com política própria, independente das casas exibidas na moeda de liquidação. |
| Quantidades e taxas em criptoativos | Usar a escala vigente do ativo efetivamente transferido ou usado para pagar a taxa. Preservar a escala histórica. |
| Cálculos intermediários | Manter precisão suficiente para conversões, rateios e consolidação até o ponto autorizado de arredondamento. |

Associar o fato à versão da política aplicada. Validar no banco a finitude, o limite de magnitude e a igualdade do valor com sua representação na escala permitida. Zeros finais excedentes não alteram o valor. Impedir que a gravação escolha uma escala incompatível com a unidade. Uma alteração de política não reescreve o histórico.

### Casos de verificação para a implementação

- Com escala monetária de duas casas, aceitar 12,340 e rejeitar 12,345 sem arredondamento automático.
- Converter US$ 1.000 pela taxa 5,123456 e obter R$ 5.123,46 na liquidação ilustrativa. Preservar a taxa original.
- Para um ativo com oito casas, aceitar 0,00000001 e rejeitar 0,000000001. Verificar a leitura posterior e a reversão na escala original.
- Com escala de 18 casas, preservar 0,000000000000000001. A mesma fração é inválida em um ativo com escala de oito casas.
- Rejeitar valores não finitos e testar os limites de cada categoria, inclusive o saldo acumulado de várias partidas válidas.

**Dimensionamento pendente.** A escolha define a estratégia. Fixar os limites numéricos antes das migrações, com base nos maiores valores, taxas e volumes de agregação previstos, conforme a [ARQ-05](../architecture/ARQ-05-financial.md). Os exemplos não fixam limites universais.
