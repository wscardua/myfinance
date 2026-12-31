# FEATURE 15 — PLANEJAMENTO POR PROJETOS

**V1.0 · escopo funcional aprovado** · v1.22 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-32](../ux/32-alertas-planejamento.md) permite ativar separadamente avisos preventivos de orçamento, metas e projetos por usuário e espaço. Todos começam desligados. O desvio confirmado independe da preferência preventiva e atualiza a mesma ocorrência com nova revisão, mesmo se a previsão já tiver sido lida. Comparar o custo provável e o realizado separadamente com o orçamento aprovado. Alertar somente acima do orçamento.

Na [UX-13](../ux/13-meta-projeto.md), exibir juntos o progresso da meta e a cobertura do projeto. Mostrar a referência, o percentual e o valor que falta em cada caso. Identificar a reserva comum sem somar as diferenças. Alterar o orçamento atualiza a cobertura e preserva o alvo da meta. Revalidar o acesso às fontes conforme a [PB-33](../contracts/33-reservas.md).

**Reservas · [PB-33](../contracts/33-reservas.md).** Preservar a cobertura vinculada ao projeto sem duplicar reservas ou expor outras contas aos participantes. Excluir da sugestão valores cuja realocação exigiria mudar um compromisso vinculado.

**Revisão de rateios · [PB-32](../contracts/32-rateios.md).** Revisar somente o plano afetado por uma redução da despesa. Permitir editar a sugestão proporcional antes de confirmar. Preservar os vínculos válidos em outros planos e as permissões de cada recurso.

**[PB-23 · Edição por campo](../contracts/23-cadastros.md).** Renomear o projeto exige autorização vigente e titularidade definida.

DIFERENCIAL INTELIGENTE CONFIRMADO PELO USUÁRIO.

Cada projeto admite [consulta privada, compartilhada ou restrita a membros selecionados](../adr/ADR-174.md). Com titular identificado, o novo projeto começa [privado por padrão](../adr/ADR-175.md).

No desktop, se o usuário perder acesso ao projeto aberto, [voltar à lista autorizada](../adr/ADR-258.md) sem abrir outro item automaticamente.

A [transferência voluntária do projeto](../adr/ADR-184.md) depende do aceite do destinatário. Durante a espera ou em caso de recusa, o titular permanece o mesmo. A troca preserva a titularidade e as permissões de contas, carteiras e documentos vinculados.

Com a [titularidade pendente após a saída](../adr/ADR-185.md), permitir somente a consulta ao projeto, orçamento e histórico autorizado por participantes anteriores ainda elegíveis. Bloquear edição, exclusão e novas concessões. Projetos privados permanecem inacessíveis aos demais membros.

Para [assumir a titularidade pendente](../adr/ADR-186.md), um participante elegível precisa da aprovação de outro participante autorizado. Manter o projeto em modo de leitura até a conclusão da troca e preservar as permissões dos recursos vinculados.

Se faltar outro aprovador habilitado, o [sucessor indicado previamente](../adr/ADR-187.md) pode assumir o projeto após a saída do titular, mediante aceite e revalidação. O titular pode alterar ou revogar a indicação enquanto ativo. Sem indicação válida ou aceite, manter a titularidade pendente.

**Exemplos**

- Viagem internacional.
- Reforma residencial.
- Casamento.
- Aquisição de veículo.

**Funcionalidades**

- [Editores autorizados pelo titular](../adr/ADR-188.md) podem atualizar cronograma, marcos e orçamento previsto do projeto ativo. Essa permissão não inclui alterar movimentações efetivas ou recursos vinculados, gerir participantes, transferir titularidade ou excluir o projeto.
- Na transferência, regularização ou sucessão, mostrar ao novo titular os editores anteriores e exigir [confirmação individual](../adr/ADR-189.md) para que continuem editando.
- Definição do objetivo.
- Construção assistida do projeto.
- Orçamento detalhado.
- Cronograma.
- Marcos definidos em conjunto com o usuário.
- Receitas e despesas associadas.
- Documentos vinculados.
- Planejado versus realizado.
- Identificação de riscos.
- Revisão de etapas.
- Acompanhamento proativo pela IA.
- Propostas de replanejamento.

O assistente deverá acompanhar o projeto após sua criação e interromper o acompanhamento proativo de atividades na conclusão.

Na [UX-43](../ux/43-encerramento-projetos.md), somente o titular vigente pode confirmar “Atividades concluídas” após revisar as pendências autorizadas. Preservar compromissos, reservas e metas. Mostrar a situação financeira separadamente, sem afirmar quitação quando a cobertura for insuficiente. A [PB-33](../contracts/33-reservas.md) mantém as liquidações posteriores vinculadas, sem reabrir o projeto.

[Integração com o motor financeiro · ADR-045](../adr/ADR-045.md)

**[Questão 10 aprovada · 30/12/2026](PENDING.md).** Permitir associar uma [meta financeira](FEATURE-14.md) e acompanhar sua evolução, o valor reservado para o projeto, o percentual de cobertura e o valor ainda necessário. Atualizar a comparação quando o orçamento mudar. Restringir os indicadores e as sugestões da IA a quem tiver acesso às fontes. Exigir confirmação antes de aplicar propostas de replanejamento.

## Melhoria futura fora da V1.0

MFA nas concessões de edição, indicações de sucessor e mudanças de titularidade. Ver [adiamento e desenho aprovado](../adr/ADR-192.md).

[Catálogo](INDEX.md)

**[MD-12 aprovada · 30/12/2026](../data-model/12-planejamento.md).** O projeto usa a mesma estrutura de itens e atribuições dos orçamentos. Revalidar o acesso ao projeto e às fontes dos valores antes de exibir resultados.
