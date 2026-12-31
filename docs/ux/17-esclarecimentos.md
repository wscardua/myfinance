# UX-17 — Esclarecimento de lançamentos no assistente

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Na [FEATURE 20](../features/FEATURE-20.md), o usuário pode informar várias operações na mesma mensagem. Quando falta a conta de uma despesa, como completar o item antes da confirmação?

| Opção | Experiência | Benefício e risco |
|---|---|---|
| A · Resposta na conversa | Pedir que o usuário digite a conta na conversa. | Permite explicar situações específicas. A resposta pode deixar dúvidas sobre qual item corrigir. |
| B · Escolha junto à despesa | Mostrar as contas elegíveis no item pendente, mantendo a resposta por texto. | Reduz a digitação e identifica o item afetado. Exige filtrar as opções por permissão e acomodar listas extensas. |

![Conta da farmácia informada por texto ou selecionada junto à despesa](17-esclarecimentos.png)

**Opção B aprovada em 31/12/2026.** No [exemplo fictício](17-esclarecimentos.svg), a conta pessoal está explícita para o mercado. A farmácia continua pendente até o usuário indicar a conta. Não copiar automaticamente a escolha do primeiro item.

## Fluxo e contrato aprovados

- Vincular o esclarecimento ao espaço, conversa, versão da proposta, item e campo. Na [PB-16](../contracts/16-respostas.md), usar opções estruturadas fornecidas pelo servidor. Validar a conta escolhida por identificador e permissão atual. Não enviar a lista de contas a um modelo externo para exibir o seletor.
- Não pré-selecionar a conta. Permitir seleção pelo teclado, resposta livre e adiamento. Em listas extensas ou indistinguíveis, pedir detalhe adicional conforme o [ADR-066](../adr/ADR-066.md). Com privacidade ativa, manter a conversa protegida e revelar apenas a [proposta selecionada](../adr/ADR-275.md).
- A escolha atualiza a proposta. O motor financeiro recalcula os efeitos da seleção na [PB-35](../contracts/35-propostas.md). Mostrar quantidade, valores e saldos antes e depois. Somente a confirmação explícita da prévia atual grava os itens selecionados.
- Verificar duas despesas iguais em contas distintas, resposta tardia, acesso revogado e confirmação apenas da despesa completa. Preservar o item adiado sem repetir o que já foi confirmado.

**Histórico · 31/12/2026.** Aprovada a opção B. Preservar itens já esclarecidos e não reapresentar lançamentos confirmados como pendentes.
