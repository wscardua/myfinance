# UX-04 — Escolha de objetivos na configuração inicial

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao entrar no espaço pessoal já criado, o usuário pode configurar o MyFinance ou deixar essa tarefa para depois. O [ADR-088](../adr/ADR-088.md) já garante orientação opcional da IA e formulário manual equivalente. A decisão define qual caminho aparece em primeiro plano.

| Opção | Entrada | Benefício e risco |
|---|---|---|
| A · Conversa primeiro | Descrever os objetivos e revisar a interpretação do assistente. Oferecer acesso direto à lista. | Permite explicar situações específicas. Pode exigir esclarecimentos e depende da disponibilidade da IA para interpretar o texto. |
| B · Seleção de objetivos | Escolher um ou mais objetivos em uma lista e oferecer ajuda do assistente na mesma tela. | Permite começar sem escrever ou chamar a IA. Uma lista extensa pode dificultar a escolha. |

![A mesma intenção expressa em texto ou por duas escolhas na lista de objetivos](04-objetivos.png)

**Opção B aprovada em 30/12/2026.** Começar sem opções pré-marcadas. A [figura](04-objetivos.svg) mostra o momento após o usuário escolher gastos e criptomoedas. Oferecer um roteiro com etapas comuns uma única vez e incluir a carteira somente como etapa sugerida. A escolha não cria lançamentos, contas ou carteiras.

## Fluxo e recuperação

- “Continuar” exige ao menos um objetivo. Sem seleção, orientar “Escolha um objetivo ou configure depois”. “Configurar depois” abre o dashboard e respeita a [retomada opcional](../adr/ADR-371.md).
- “Quero ajuda do assistente” mantém as escolhas. Se a IA estiver indisponível, preservar o formulário e a navegação manual. Restringir explicações ao [contexto mínimo](../adr/ADR-228.md).
- Ao retomar, abrir a etapa indicada pelo servidor com [resumo de progresso](../adr/ADR-373.md). Não forçar o usuário a responder novamente. Ao trocar de espaço, ocultar o rascunho e ignorar retornos tardios.
- Usar caixas de seleção identificadas por texto, acionáveis por teclado e com estado anunciado. Empilhar ações com zoom e manter o foco na opção ativa.

## Complemento da PB-17

Reutilizar [SaveSetupDraft](../contracts/17-configuracao.md) com step_id de objetivos e draft tipado SetupObjectives com 1 · objectives repeated enum. Aceitar identificadores distintos do catálogo vigente. As quatro opções ilustradas são exemplos. Vincular o rascunho à revisão, ao titular e ao espaço pessoal. Manter a mesma estrutura ao alternar entre assistente e formulário. Gravar somente escolhas confirmadas pelo usuário como rascunho privado. Não persistir a conversa no campo de objetivos nem converter as respostas em preferências permanentes.

Conferir que selecionar dois objetivos não duplica etapas comuns. Testar interrupção ao salvar e recuperação por GetSetupOutcome, acesso por outro membro e retomada sem IA externa. Os testes são previstos para o desenvolvimento.

**Histórico · 30/12/2026.** Aprovada a seleção direta. A conversa permanece disponível como ajuda. Ao mudar os objetivos, recalcular o roteiro e preservar etapas independentes já preenchidas.
