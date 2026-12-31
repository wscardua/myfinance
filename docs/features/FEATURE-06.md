# FEATURE 06 — FORNECEDORES

**V1.0 · escopo funcional aprovado** · v1.6 · 31/12/2026 · [Índice](../INDEX.md)

Na [UX-38](../ux/38-cadastros.md), “Criar e selecionar” confirma o cadastro separadamente. Informar antes que ele permanece salvo mesmo se a operação principal for cancelada. Revalidar a seleção ao confirmar a operação. Aceitar nomes alternativos e categoria padrão opcional. Não mesclar fornecedores automaticamente. Ver [PB-23](../contracts/23-cadastros.md).

**[PB-23 · Edição por campo](../contracts/23-cadastros.md).** Editar nome ou categoria padrão preserva as classificações anteriores. Remover a categoria exige seleção explícita.

- Pessoas físicas e jurídicas.
- Nomes alternativos e aliases.
- Identificação em extratos.
- Categoria padrão.
- Histórico financeiro.
- Documentos relacionados.
- Identificação de duplicidades.
- Mesclagem de fornecedores.
- Reconhecimento inteligente.
- Sugestão de criação quando inexistente.

**[Questão 6 aprovada · 30/12/2026](PENDING.md).** Manter os cadastros privados por workspace. Oferecer [sugestões de correspondência](FEATURE-21.md) por nome, abreviação ou apelido e de criação quando necessário. Permitir vínculo posterior a uma despesa sem alterar sua descrição original.

Exigir confirmação específica para mesclar duplicidades e validar o acesso no servidor. Preservar o histórico das movimentações e as permissões sobre cada recurso, inclusive documentos. Não mesclar fornecedores de espaços distintos nem tratar compras legítimas como duplicatas por terem o mesmo fornecedor.

**[PB-24 · Prévia obrigatória](../contracts/24-mesclagem.md).** Mostrar o fornecedor que permanecerá ativo, os vínculos afetados e eventuais diferenças de categoria padrão antes de confirmar. Manter cada compra distinta no histórico consolidado. Se o impacto mudar, renovar a prévia e a confirmação.

[Catálogo](INDEX.md)
