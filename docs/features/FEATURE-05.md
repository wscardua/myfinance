# FEATURE 05 — CATEGORIAS E SUBCATEGORIAS

**V1.0 · escopo funcional aprovado** · v1.8 · 31/12/2026 · [Índice](../INDEX.md)

Na [UX-38](../ux/38-cadastros.md), “Criar e selecionar” confirma o cadastro separadamente. Informar antes que ele permanece salvo mesmo se a operação principal for cancelada. Revalidar a seleção ao confirmar a operação. Validar direção e hierarquia sem reclassificar operações anteriores. Ver [PB-23](../contracts/23-cadastros.md).

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Impedir o arquivamento com subcategoria ativa, regra, orçamento ou padrão vigente dependente. Manter as classificações históricas.

**[PB-23 · Edição por campo](../contracts/23-cadastros.md).** Editar nome, ícone ou cor preserva a direção e a hierarquia.

- Estrutura inicial sugerida.
- Categorias personalizadas.
- Hierarquia de subcategorias.
- Separação de receitas e despesas.
- Ícones e cores.
- Mesclagem de categorias.
- Reclassificação em lote conforme a [PB-26](../contracts/26-classificacao.md). Confirmar somente os itens aptos e manter os demais inalterados. Se um item confirmado mudar antes da gravação, interromper o lote inteiro e solicitar nova revisão.
- Arquivamento.
- Sugestão de novas categorias pela IA.

**[Questão 5 aprovada · 29/12/2026](PENDING.md).** Oferecer filtro “A classificar” para receitas e despesas manuais sem categoria. Permitir classificação individual ou em lote com revalidação de acesso por recurso, histórico e [reprocessamento dos indicadores afetados](../adr/ADR-023.md). As [sugestões da IA](FEATURE-21.md) dependem de confirmação.

**[PB-24 · Prévia obrigatória](../contracts/24-mesclagem.md).** Conferir origem, destino e vínculos afetados antes de confirmar. Impedir ciclos e mesclagens entre receitas e despesas. Se o impacto mudar, renovar a prévia e a confirmação.

[Catálogo](INDEX.md)
