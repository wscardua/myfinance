# UX-07 — Conciliação de pagamentos agrupados

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Uma saída no extrato pode corresponder a vários lançamentos existentes. O [ADR-025](../adr/ADR-025.md) exige revisão dos agrupamentos. A decisão define como começar essa revisão na [FEATURE 18](../features/FEATURE-18.md).

| Opção | Primeira tela | Benefício e risco |
|---|---|---|
| A · Seleção manual | Abrir a lista de movimentos e oferecer sugestões sob demanda. | Favorece a conferência individual. Exige localizar os itens de cada pagamento. |
| B · Sugestão para revisão | Apresentar uma combinação plausível com os motivos, valores e acesso à seleção manual. | Reduz a busca. A soma exata pode induzir o usuário a aceitar lançamentos sem relação com o pagamento. |

![Seleção manual ou revisão de uma sugestão para o pagamento de uma oficina](07-conciliacao.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](07-conciliacao.svg), serviço e peças somam R$ 900,00. A data e a oficina coincidem. Esses indícios ajudam a encontrar os itens, mas o usuário precisa conferir e confirmar os dois vínculos. O valor que sobra para conciliar é distinto do saldo bancário.

## Fluxo e contrato aprovados

- Havendo várias combinações plausíveis, permitir compará-las sem marcar uma opção. Sem sugestão, oferecer busca manual. Manter a navegação por teclado e respeitar a ocultação de valores.
- Na [PB-08](../contracts/08-conciliacao.md), usar GetReconciliationSuggestions com 1 · workspace_id e 2 · evidence_id strings UUID, 3 · evidence_version int64 positiva. Retornar alternativas com alocações versionadas, motivos seguros e valores restantes em cada lado calculados pelo motor financeiro. Limitar a busca a movimentos autorizados e compatíveis com a conta, direção e moeda.
- Revisar permite ajustar ou adiar sem reservar valores. Mostrar eventuais valores parciais e pedir confirmação explícita do conjunto exato por ConfirmReconciliation. Criar ou liquidar movimentos exige confirmação própria.
- Verificar duas combinações com a mesma soma, alocação parcial, perda de acesso e alteração concorrente. Se um item mudar, reabrir a revisão do grupo inteiro sem gravar os demais vínculos.

**Histórico · 31/12/2026.** Aprovada a opção B. A seleção manual permanece acessível em todos os casos. Consultar sugestões não cria vínculos ou reservas.
