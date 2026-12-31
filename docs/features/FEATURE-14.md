# FEATURE 14 — METAS FINANCEIRAS

**V1.0 · escopo funcional aprovado** · v1.10 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-32](../ux/32-alertas-planejamento.md) permite ativar separadamente avisos preventivos de orçamento, metas e projetos por usuário e espaço. Todos começam desligados. O desvio confirmado independe da preferência preventiva e atualiza a mesma ocorrência com nova revisão, mesmo se a previsão já tiver sido lida. Comparar a previsão provável na data da meta com o alvo. Confirmar o desvio somente ao fim do prazo com valor efetivo inferior ao alvo.

A [UX-43](../ux/43-encerramento-projetos.md) mantém a meta, seu alvo e suas reservas ao concluir o projeto vinculado. Não inferir que a meta foi atingida.

Na [UX-13](../ux/13-meta-projeto.md), exibir juntos o progresso da meta e a cobertura do projeto. Mostrar a referência, o percentual e o valor que falta em cada caso. Identificar a reserva comum sem somar as diferenças. Alterar o orçamento atualiza a cobertura e preserva o alvo da meta. Revalidar o acesso às fontes conforme a [PB-33](../contracts/33-reservas.md).

**Reservas · [PB-33](../contracts/33-reservas.md).** A realocação virtual preserva o total da reserva e o vínculo com a meta. Manter visível eventual insuficiência restante.

**[PB-23 · Edição por campo](../contracts/23-cadastros.md).** Renomear a meta preserva reservas e vínculos com projetos.

- Curto, médio e longo prazo.
- Valor-alvo e prazo.
- Priorização de objetivos.
- Plano de contribuições.
- Acompanhamento da evolução.
- Associação a contas.
- Identificação de desvios.
- Replanejamento assistido.

[Integração com o motor financeiro · ADR-045](../adr/ADR-045.md)

**[Questão 10 aprovada · 30/12/2026](PENDING.md).** Vincular opcionalmente uma meta a um [projeto](FEATURE-15.md). Acompanhar a evolução pelo valor-alvo da meta e mostrar separadamente a cobertura do orçamento do projeto. O vínculo preserva permissões e não movimenta nem duplica reservas.

[Catálogo](INDEX.md)

**[MD-12 aprovada · 30/12/2026](../data-model/12-planejamento.md).** Manter a meta independente e relacionar reservas e projetos sem copiar saldos ou ampliar permissões.
