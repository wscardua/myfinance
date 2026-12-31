# UX-18 — Controles de personalização do assistente

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

A [FEATURE 26](../features/FEATURE-26.md) já separa a pausa de sugestões proativas da suspensão do aprendizado pessoal. Como ajudar o usuário a entender e ajustar os dois controles no espaço atual?

| Opção | Experiência | Benefício e risco |
|---|---|---|
| A · Seções separadas | Mostrar os estados no resumo e abrir uma configuração por vez. | Dá espaço para explicações detalhadas. Exige navegar para conferir os efeitos de cada escolha. |
| B · Mesmo painel | Exibir o estado, o efeito e a ação de cada controle na mesma tela. | Permite conferir o que continua ativo. Exige distinguir claramente o alcance das duas ações. |

![Sugestões pausadas e aprendizado pessoal ativo em duas alternativas de configuração](18-personalizacao.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](18-personalizacao.svg), o usuário pausou as sugestões e manteve o aprendizado. A imagem ilustra uma combinação possível. Não define os valores iniciais.

## Fluxo e contrato aprovados

- Mostrar o usuário e o espaço de aplicação. Conforme o [ADR-104](../adr/ADR-104.md), pausar sugestões opcionais mantém pedidos diretos, esclarecimentos necessários e alertas financeiros. Retomar sem acumular sugestões do intervalo.
- Antes de suspender o aprendizado, explicar que atividades abrangidas pelo período seguirão excluídas após a retomada. Preservar preferências explícitas e o controle independente das sugestões, conforme o [ADR-105](../adr/ADR-105.md). Manter acesso a [Minhas Memórias](../adr/ADR-098.md).
- Consultar os dois estados no servidor conforme a [PB-36](../contracts/36-aprendizado.md). Enviar apenas o controle alterado, estado desejado, versão esperada e chave de intenção. Derivar o usuário da sessão. Mostrar a mudança após confirmação do servidor. Em conflito, renovar a consulta sem sobrescrever a outra escolha.
- Conferir as quatro combinações, navegação por teclado, estado anunciado por leitor de tela, troca de espaço e perda de conexão. Revalidar também em tarefas iniciadas antes da pausa.

**Histórico · 31/12/2026.** Aprovada a opção B. Preservar o histórico das suspensões conforme a [MD-15](../data-model/15-memorias.md).
