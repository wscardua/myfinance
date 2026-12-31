# FEATURE 03 — RECEITAS E DESPESAS

**V1.0 · escopo funcional aprovado** · v1.22 · 31/12/2026 · [Índice](../INDEX.md)

Na [UX-38](../ux/38-cadastros.md), “Criar e selecionar” confirma o cadastro separadamente. Informar antes que ele permanece salvo mesmo se a operação principal for cancelada. Revalidar a seleção ao confirmar a operação. Permitir criar uma categoria ou, na despesa, um fornecedor. Manter disponível o nome livre sem cadastro. Ver [PB-23](../contracts/23-cadastros.md).

**Painel adaptável · [UX-01](../ux/01-area-de-trabalho.md).** Ao registrar uma despesa manual, manter a lista protegida ao fundo. A revelação de valores fica restrita ao formulário quando a privacidade global estiver ativa. Em janela estreita ou por escolha do usuário, ocupar a área inteira.

**Aprendizado pessoal · [PB-36](../contracts/36-aprendizado.md).** Permitir selecionar várias compras para exclusão do aprendizado pessoal. Preservar os lançamentos e manter a escolha ao conciliar ou reimportar a mesma compra identificada.

- Lançamentos manuais. A [PB-06](../contracts/06-operacoes.md) separa os métodos de receita, despesa, correção, reversão e estorno.
- [Validar com teclado e leitor de tela](../adr/ADR-350.md) o cadastro, a correção de erros, a conferência e a confirmação de um lançamento manual. Respeitar a ocultação de dados também nos anúncios acessíveis.
- [Reorganizar campos e ações conforme a largura disponível](../adr/ADR-351.md) ao alterar o zoom ou redimensionar a janela. Preservar o preenchimento e o foco no lançamento manual, com acesso aos erros e à confirmação.
- [Revelar valores apenas no formulário](../adr/ADR-268.md) quando a ocultação global estiver ativa. Permitir corrigir a categoria sem revelar o montante e exigir revisão antes de confirmar qualquer alteração monetária.
- [Ocultar descrições e observações de lançamentos](../adr/ADR-269.md) com a privacidade ativa em consultas e formulários. Revelar apenas o campo escolhido por clique ou teclado, independentemente dos valores. Encerrar a exibição ao sair da tela ou fechar o formulário.
- [Proteger a lista de anexos](../adr/ADR-270.md) com rótulos genéricos e sem prévias quando a privacidade estiver ativa. Listar e contar apenas documentos autorizados. Permitir revelar cada nome sem abrir o arquivo e ocultá-lo ao sair da tela ou fechar o formulário.
- Com a privacidade ativa, [confirmar cada abertura de documento original](../adr/ADR-271.md) após aviso de exposição integral. Revalidar o acesso no servidor e manter as demais telas protegidas. A visualização não concede permissão de exportação.
- [Comparar edições concorrentes ao reconectar](../adr/ADR-261.md). Reaplicar somente alterações escolhidas pelo usuário em campos editáveis e revalidar a versão ao salvar.
- [Em conflito no mesmo campo](../adr/ADR-262.md), mostrar o valor original como referência e permitir escolher entre o valor atual e a edição local. Manter o original apenas na memória da sessão.
- [Exigir escolha explícita por campo conflitante](../adr/ADR-263.md), sem pré-seleção. Mostrar o progresso e bloquear o salvamento enquanto houver conflitos pendentes. Permitir manter toda a versão atual sem gravar.
- [Ao renovar a comparação](../adr/ADR-264.md), destacar escolhas ainda válidas, reabrir conflitos novos ou afetados sem seleção, atualizar o progresso e exigir nova ação para salvar.
- Lançamentos previstos e realizados.
- Categorias e subcategorias.
- Fornecedores.
- Divisão de uma transação entre categorias. Na [leitura de comprovantes](FEATURE-19.md), preservar uma única movimentação e conferir a soma das categorias com o total da compra antes de aplicar a divisão.
- Tags.
- Observações.
- Anexação de documentos.
- Data de competência.
- Data de vencimento.
- Data de efetivação.
- Pagamentos parciais.
- Estornos.
- Ajustes.
- Histórico de alterações.
- [Excluir uma compra do aprendizado pessoal e desfazer a escolha](../adr/ADR-108.md) sem alterar o lançamento financeiro. A mesma escolha pode ser revista em [Minhas Memórias](../adr/ADR-109.md).
- [Participação de compras compartilhadas no aprendizado pessoal](../adr/ADR-110.md) desativada por padrão, com escolha privada por membro e por compra, independente do rateio.

**[Questão 5 aprovada · 29/12/2026](PENDING.md).** Permitir salvar receitas e despesas manuais sem categoria. Exibir “A classificar” e incluir o valor uma única vez no total correspondente, preservando a distinção entre previsto e realizado. Classificar depois mantém saldo, moeda, valor liquidado e histórico.

**[Questão 6 aprovada · 30/12/2026](PENDING.md).** Permitir salvar sem fornecedor, com nome livre ou com um [fornecedor do workspace](FEATURE-06.md). Permitir vínculo posterior confirmado, preservando descrição, histórico e valores da despesa.

[Catálogo](INDEX.md)
