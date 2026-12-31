# FEATURE 18 — CONCILIAÇÃO

**V1.0 · escopo funcional aprovado** · v1.8 · 31/12/2026 · [Índice](../INDEX.md)

- Identificação de duplicidades.
- Correspondência por valor, data e descrição.
- Correspondência aproximada.
- Conciliação de lançamentos previstos.
- Identificação de transferências. Conforme a [PB-28](../contracts/28-transferencias.md), manter o crédito sem saída confirmada pendente e fora do saldo registrado. Se a transferência já existir, conciliar a ponta disponível sem repetir o movimento.
- Divergências com [conferência guiada de comprovantes e lançamentos](../adr/ADR-081.md). A investigação preserva os vínculos e o histórico.
- Conciliação automática conforme critérios confiáveis.
- Revisão manual de casos ambíguos.
- Conforme a [PB-29](../contracts/29-fechamento.md), um crédito pendente com possível impacto no saldo impede o fechamento do período na conta de destino. A falta de comprovante de um movimento já conferido gera aviso se a pendência for apenas documental.
- A [UX-07](../ux/07-conciliacao.md) apresenta os motivos, os valores e o que restaria para conciliar de cada lado. Comparar alternativas sem pré-seleção quando houver ambiguidade. Oferecer seleção manual mesmo sem sugestão. Exigir revisão e confirmação explícita do grupo.
- A [PB-08](../contracts/08-conciliacao.md) confirma em uma única transação as alocações de cada grupo revisado. Um conflito impede a gravação do grupo inteiro. Desfazer um vínculo libera apenas o valor correspondente nos dois lados e preserva o saldo bancário.

**[Questão 11 aprovada · 30/12/2026](PENDING.md).** Na reversão de um lote, separar os vínculos de conciliação dos movimentos preexistentes. Revisar dependências, preservar a evidência externa e bloquear operações que afetem [períodos fechados](../adr/ADR-042.md). Revalidar permissões e alocações antes de executar a seleção confirmada.

[Catálogo](INDEX.md)
