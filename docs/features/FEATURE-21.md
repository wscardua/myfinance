# FEATURE 21 — CLASSIFICAÇÃO INTELIGENTE

**V1.0 · escopo funcional aprovado** · v1.11 · 30/12/2026 · [Índice](../INDEX.md)

DIFERENCIAL INTELIGENTE CONFIRMADO.

- [Reconhecimento de fornecedores](FEATURE-06.md) por nome, apelidos e abreviações no workspace autorizado. Aplicar os [critérios de evidência](../adr/ADR-091.md) às sugestões de vínculo, criação e duplicidade. A [mesclagem](PENDING.md) exige confirmação própria.
- Categorias e subcategorias.
- Classificação baseada em regras aprendidas.
- [Regras individuais privadas e compartilhamento explícito](../adr/ADR-096.md) de condição e categoria sugerida no workspace. Pedir esclarecimento se houver conflito sem escolha clara. Oferecer [preferência pessoal para o mesmo conflito](../adr/ADR-097.md) com aceite separado e revalidação antes de sugerir.
- Classificação em lote conforme a [PB-26](../contracts/26-classificacao.md). Mostrar quais sugestões podem ser aplicadas e exigir confirmação do conjunto exato. Revalidar cada proposta na gravação. Uma sugestão pendente exige nova seleção e confirmação.
- Oferecer sugestões para [lançamentos manuais sem categoria](PENDING.md) quando houver evidência autorizada. Exigir [validação no servidor e confirmação](../adr/ADR-046.md) para os itens selecionados. Preservar a classificação manual quando a IA estiver indisponível.
- Identificação de categorias inexistentes.
- [Confiança por tipo de sugestão](../adr/ADR-092.md) com evidências distintas e atenção às correções e ao contexto. Oferecer [sugestões de categoria](../adr/ADR-091.md) com evidência suficiente e autorizada, permitindo consultar o motivo, corrigir ou descartar o padrão. A escolha para um item não autoriza aplicação em lote.
- Revisão de incertezas.
- Aprendizado contínuo com [reavaliação por eventos e validade temporal](../adr/ADR-093.md). Suspender a sugestão enquanto a validade do padrão estiver incerta.

**[Questão 12 aprovada · 30/12/2026](PENDING.md).** Agrupar as sugestões por categoria na prévia de um [comprovante](FEATURE-19.md). Permitir corrigir cada item ou escolher uma categoria única. Aprender somente com correções autorizadas e respeitar as exclusões de aprendizado. A divisão exige confirmação e preserva uma única movimentação.

[Catálogo](INDEX.md)
