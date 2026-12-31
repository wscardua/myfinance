# UX-42 — Simulações salvas após perda de acesso

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de privacidade e continuidade

Uma [simulação salva](../features/FEATURE-16.md) usava duas contas e o usuário perdeu acesso a uma delas. A [MD-11](../data-model/11-simulacoes.md) já impede exibir resultados, comparações e explicações que dependam da fonte restrita. Como permitir que o usuário continue o planejamento?

| Opção | Fluxo disponível | Consequência |
|---|---|---|
| A · Começar novamente | Informar que parte do resultado está indisponível e oferecer uma simulação em branco. | Simplifica o isolamento. Exige digitar novamente as hipóteses ainda permitidas. |
| B · Reaproveitar hipóteses autorizadas | Oferecer “Criar nova simulação” com as hipóteses independentes que continuam autorizadas. O usuário revisa as fontes e solicita o cálculo. | Reduz retrabalho. Exige verificar a origem de cada campo para impedir divulgação indireta. |

**Opção B aprovada em 31/12/2026.** Exigir que a simulação e o espaço ainda estejam acessíveis. Se não for possível comprovar a independência de uma hipótese, omiti-la. Manter a criação em branco disponível.

## Fluxo aprovado

- Revalidar permissões no servidor ao abrir, copiar, calcular e salvar. Remover dados restritos da tela e da memória local. Se o acesso à própria simulação tiver sido revogado, não oferecer cópia nem revelar sua existência.
- Preservar apenas hipóteses autorizadas que não dependam da fonte removida. Não transportar saldos antigos, nomes de recursos restritos ou resultados derivados. Solicitar nova seleção de fontes entre as disponíveis.
- Recalcular somente após ação explícita. Mostrar data, cobertura e hipóteses do novo cálculo. Impedir comparações ou diferenças que permitam reconstruir informações restritas. Não preencher lacunas com zero.
- Salvar como simulação independente somente a pedido. Preservar as versões anteriores sob as políticas de acesso e retenção. Não criar compromissos nem alterar o saldo real.

A [PB-13](../contracts/13-projecoes.md) detalha a retomada por campo. Se o próprio recurso ficar inacessível, aplicar o [ADR-258](../adr/ADR-258.md).

## Exemplo fictício

O usuário digitou uma compra hipotética de R$ 800. Uma conta usada no cálculo deixa de estar disponível. Se o valor digitado continuar autorizado e independente dessa conta, permitir reaproveitá-lo. O usuário escolhe as fontes atuais e solicita outra [comparação de compra](11-simulacao.md). Não mostrar o saldo anterior nem a diferença entre os dois resultados.
