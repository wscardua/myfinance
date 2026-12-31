# FEATURE 02 — CONTAS FINANCEIRAS

**V1.0 · escopo funcional aprovado** · v1.15 · 31/12/2026 · [Índice](../INDEX.md)

Na [UX-38](../ux/38-cadastros.md), “Criar e selecionar” confirma o cadastro separadamente. Informar antes que ele permanece salvo mesmo se a operação principal for cancelada. Revalidar a seleção ao confirmar a operação. Criar a instituição apenas no espaço atual, sem abrir conta nem registrar saldo. Ver [PB-23](../contracts/23-cadastros.md).

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Impedir o arquivamento com saldo positivo ou negativo, subconta ativa, transferência em trânsito ou operação futura dependente. A reativação exige autorização própria.

**[PB-23 · Edição por campo](../contracts/23-cadastros.md).** Renomear a conta preserva instituição, saldo e moeda.

- [Instituições globais e privadas do workspace](PENDING.md). Permitir cadastrar uma instituição ausente do catálogo global e distinguir sua origem. Manter o cadastro privado restrito ao espaço e aos usuários autorizados, sem publicação automática.
- Cadastro e alteração de contas. O [primeiro fluxo aprovado](../roadmap/V01.md) cobre o cadastro e a consulta de uma conta de saldo em BRL. A V0.2 amplia os tipos de conta e as moedas.
- [Visibilidade por conta](../adr/ADR-174.md) independente da visibilidade dos documentos vinculados. Novas contas com titular identificado ficam [privadas por padrão](../adr/ADR-175.md).
- No desktop, se o usuário perder acesso à conta aberta, [voltar à lista autorizada](../adr/ADR-258.md) sem abrir outro item automaticamente.
- Contas correntes.
- Poupanças.
- Contas digitais.
- Contas internacionais.
- Carteiras digitais.
- Dinheiro em espécie.
- Contas de reserva. A [PB-33](../contracts/33-reservas.md) permite escolher uma reserva e revisar alternativas de cobertura na mesma moeda. Exibir o corte usado no cálculo do saldo livre e manter o déficit residual visível.
- [Reservas virtuais](../adr/ADR-040.md) com alocações por conta e moeda e histórico próprio.
- Múltiplas contas por instituição.
- Múltiplas contas na mesma moeda.
- Contas em moedas diferentes.
- [Subcontas aprovadas](PENDING.md) com moeda, saldo e extrato próprios. A conta principal funciona como agrupador, sem saldo próprio nem lançamentos diretos. Registrar saldos iniciais e movimentações nas contas independentes ou nas subcontas.
- O motor financeiro consolida uma única vez cada conta autorizada e incluída. Agrupar contas não concede acesso às subcontas. Respeitar a [gestão multimoedas](FEATURE-29.md) e separar reservas virtuais dos saldos patrimoniais.
- Registro de saldo inicial. A [UX-05](../ux/05-saldo-inicial.md) mostra na mesma tela o saldo antes da primeira movimentação da data escolhida. A abertura compõe o saldo sem gerar receita ou despesa. Ao mudar a data, solicitar o valor correspondente e renovar a prévia. Adiar mantém a abertura pendente.
- Saldo atualizado. A [MD-05](../data-model/05-contas.md) separa contas financeiras (financial.accounts), contas contábeis (financial.ledger_accounts) e saldos atuais (financial.current_balances). Cada conta independente ou subconta tem uma conta contábil de saldo por moeda habilitada. Agrupadoras não recebem partidas nem têm saldo próprio.
- Saldo histórico.
- Extrato individual.
- Conciliação de saldo.
- Ajustes rastreáveis.
- Arquivamento e reativação.
- Fechamento opcional por conta conforme a [PB-29](../contracts/29-fechamento.md). Mostrar bloqueios financeiros e avisos documentais antes de confirmar o corte.
- Inclusão ou exclusão da consolidação.
- Vinculação de documentos.
- Personalização de nome, ícone e cor.
- Análise inteligente de movimentações.

[Gestão cambial aprovada](../adr/ADR-031.md) · [Questões de refinamento](PENDING.md)

[Catálogo](INDEX.md)
