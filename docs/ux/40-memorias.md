# UX-40 — Exclusão de memórias pessoais em lote

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de privacidade

A central [Minhas Memórias](../adr/ADR-098.md) já permite consultar, corrigir e excluir memórias pessoais. Como tratar a exclusão de vários padrões inferidos no mesmo espaço?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Individual | Revisar e confirmar a exclusão de cada memória separadamente. | Reduz o alcance de um engano. Exige várias confirmações para retirar sugestões relacionadas. |
| B · Seleção múltipla | Manter a exclusão individual e permitir revisar e excluir os padrões selecionados em uma única confirmação. | Facilita controlar a personalização. Uma seleção equivocada pode eliminar vários padrões úteis. |

**Opção B aprovada em 31/12/2026.** Limitar o lote aos padrões inferidos do próprio usuário no espaço atual. Manter preferências globais, memórias confirmadas e regras compartilhadas fora da seleção em lote.

## Fluxo aprovado

- Mostrar origem autorizada, finalidade, escopo e quantidade selecionada. Sem pré-seleção ou inclusão automática de resultados futuros. Ao trocar de espaço, limpar a seleção e revalidar permissões.
- Oferecer “Excluir selecionadas” e a alternativa explícita de [bloquear novas sugestões](../adr/ADR-099.md) nos contextos revisados. Mostrar o alcance de cada bloqueio antes da decisão. Uma exclusão simples não cria bloqueio.
- Revalidar versões, titularidade e acesso às fontes da [MD-15](../data-model/15-memorias.md). Se algum item mudar ou ficar indisponível, solicitar nova revisão sem aplicar o lote parcialmente nem revelar dados restritos.
- Interromper o uso dos padrões excluídos, inclusive por tarefas em andamento. Impedir recriação pelo histórico antigo. Manter lançamentos, documentos, preferências de terceiros e [exclusões de compras do aprendizado](../contracts/36-aprendizado.md) intactos.

A [PB-36](../contracts/36-aprendizado.md) distingue a exclusão de padrões da exclusão de compras do aprendizado. A [MD-15](../data-model/15-memorias.md) separa o controle de descarte dos bloqueios opcionais.

## Exemplo fictício

O usuário seleciona três padrões de classificação de fornecedores. Confirma a exclusão simples. As despesas continuam classificadas, os três padrões deixam de orientar novas respostas e uma quarta memória permanece ativa. Sugestões semelhantes exigem evidências independentes posteriores à exclusão.
