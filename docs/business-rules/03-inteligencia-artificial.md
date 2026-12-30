# Bloco 3 — Inteligência artificial

**Em análise · RN-03.01 pendente** · v1.0 · 30/12/2026 · [Etapa 6](INDEX.md)

## Regras vigentes

- A [classificação](../features/FEATURE-21.md) considera evidências autorizadas. Revalidar propostas no servidor e exigir [confirmação](../adr/ADR-046.md) dos itens selecionados antes de mudanças financeiras.
- O [assistente](../features/FEATURE-22.md) é opcional na configuração inicial. Manter a alternativa manual e revalidar o acesso às fontes das [memórias](../adr/ADR-098.md), inclusive em segundo plano.
- Conforme a [questão 14](../features/PENDING.md), o motor financeiro calcula o [índice informativo de 0 a 100](../features/FEATURE-27.md). Analytics fornece indicadores e histórico. A IA pode explicar a nota, que permanece disponível sem IA externa e não se destina à avaliação de crédito. Separar resultados observados e simulados.

## RN-03.01 — Índice de saúde financeira

**Pendente de aprovação.** Definir como combinar os indicadores e quando há dados suficientes para mostrar a nota geral.

| Opção | Método | Consequência |
|---|---|---|
| A · Cobertura integral | Média simples das seis notas, exigindo todas. | Facilita a comparação, mas uma única lacuna impede a nota geral. |
| B · Cobertura mínima | Média ponderada com pelo menos 80% do peso e as três dimensões obrigatórias. | Admite lacunas limitadas. A composição pode mudar e restringir comparações. |

### Recomendação para validação

**Opção B.** Proposta de pesos para a primeira versão do método, sujeitos a validação pelo proprietário.

| Dimensão | Peso | Obrigatória |
|---|---:|---|
| Equilíbrio entre receitas e despesas | 25% | Sim |
| Comprometimento da renda | 20% | Sim |
| Regularidade dos pagamentos | 15% | Sim |
| Reservas | 15% | Não |
| Capacidade de poupança | 15% | Não |
| Endividamento | 10% | Não |

Somar os produtos de cada nota válida de 0 a 100 pelo respectivo peso e dividir pela soma dos pesos válidos. Calcular com precisão decimal e arredondar apenas a apresentação conforme o [ADR-037](../adr/ADR-037.md). Mostrar cobertura, período, versão, contribuições e limitações. Com cobertura insuficiente ou dimensão obrigatória ausente, mostrar apenas os indicadores válidos. Distinguir ausência de dados de valor zero comprovado.

Revalidar as permissões das fontes e dos derivados conforme [REV-03, REV-04 e REV-07](../architecture/REVIEW.md). Comparar períodos equivalentes apenas com a mesma versão, composição e escopo autorizado. Os critérios de conversão dos indicadores em notas individuais ainda exigem definição. Os pesos são uma proposta de produto sem validação empírica.

**Exemplo proposto.** Sem endividamento informado, a cobertura é de 90% se as outras cinco dimensões forem válidas. Com notas de 80, 70, 100, 60 e 80 na ordem da tabela, a média é 7.000 ÷ 90, aproximadamente 77,78. Se faltar apenas regularidade, a cobertura de 85% não basta porque essa dimensão é obrigatória.
