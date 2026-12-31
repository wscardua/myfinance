# UX-01 — Área de trabalho para ações frequentes

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao iniciar um lançamento na lista ou abrir um chamado no portal, quanto do contexto original deve permanecer visível?

| Opção | Comportamento | Benefício e risco |
|---|---|---|
| A · Página dedicada | Substituir a lista pela tarefa e oferecer retorno à posição anterior. | Amplia a área de revisão. Consultar novamente a lista exige alternar telas. |
| B · Painel lateral adaptável | Abrir a tarefa à direita da lista quando houver espaço. Ocupar a área inteira em largura reduzida ou por escolha do usuário. | Mantém o contexto e facilita tarefas repetidas. Exige preservar foco, privacidade e dados ao redimensionar. |

![Comparação da mesma despesa em página dedicada e painel lateral com a lista de origem preservada](01-layout.svg)

**Opção B aprovada em 30/12/2026.** Aplicar inicialmente aos dois fluxos do [ADR-350](../adr/ADR-350.md). No desktop, preservar a navegação por tarefa e a proteção dos valores. No portal, manter o atendimento direto. O [painel de solicitações do usuário](../adr/ADR-323.md) continua com a regra já aprovada. Operações extensas, como conciliação de extratos, terão especificação própria.

## Composição e parâmetros de referência

O painel preserva a lista quando houver espaço e ocupa a área inteira quando necessário ou a pedido do usuário. Aplicar o espaçamento por tarefa da [UX-02](02-densidade.md). As medidas de referência podem ser refinadas após testes.

- Cabeçalho com título da tarefa, contexto e ações “Expandir” e “Fechar”. Corpo com uma coluna de campos na ordem de revisão. Rodapé com “Cancelar” e a ação principal por extenso. Manter o campo ativo, sua mensagem de erro e os botões alcançáveis com zoom.
- Como referência para o protótipo, reservar 440 a 560 px ao painel e ao menos 480 px úteis à lista. Se essa combinação não couber após descontar navegação e margens, usar a área inteira. Recalcular com a largura disponível. Preservar dados digitados, seleção e foco. As medidas são hipóteses de desenho.
- Títulos de 22 px, campos de 16 px, rótulos de 14 px, números tabulares e intervalos de 8, 16 e 24 px como ponto de partida. Usar azul na ação principal, vermelho em erros com texto e superfícies neutras. Validar os dois temas, inclusive o foco. A figura mostra dados fictícios em tema claro.
- Ao abrir, anunciar o título e mover o foco para a tarefa. Manter a lista de fundo inativa durante a edição. Tab e Shift+Tab percorrem a tarefa. Esc e “Fechar” seguem a mesma regra de proteção contra descarte. Ao sair, restaurar o foco na origem autorizada e preservar filtros e posição. Se o acesso for revogado, retirar os dados protegidos e retornar à área permitida.

## Fluxo 1 · Registrar despesa no desktop

Na [UX-38](38-cadastros.md), ao criar categoria ou fornecedor, manter os dados autorizados do formulário em memória. Anunciar a gravação independente. Ao cancelar a criação, retornar ao campo sem substituir a escolha anterior. Após sucesso, selecionar o novo item e restaurar o foco sem enviar a despesa.

A partir de [Receitas e despesas](../features/FEATURE-03.md), selecionar “Registrar despesa”. A conta define a moeda. Preencher valor positivo e data de efeito. Categoria, descrição e fornecedor são opcionais. Sem categoria, indicar “A classificar”.

| Estado | Apresentação e ação | Contrato |
|---|---|---|
| Privacidade ativa | Iniciar com “Valor oculto”. “Mostrar valores neste formulário” revela apenas a tarefa. A lista continua protegida, inclusive nos anúncios. | [ADR-268](../adr/ADR-268.md). Encerrar a revelação local ao fechar. |
| Dado inválido | Destacar e anunciar o primeiro erro. Para valor zero, usar “Informe um valor maior que zero.” Preservar os demais campos. | [PB-04](../contracts/04-compatibilidade.md). Respeitar moeda, escala e formato regional. |
| Revisão | “Revisar despesa” mostra conta, valor, moeda, data e dados opcionais. Oferecer “Editar” e “Confirmar despesa”. | Revisar não grava. A confirmação chama RecordExpense da [PB-06](../contracts/06-operacoes.md) com uma chave de intenção. |
| Resultado | Após o recibo, anunciar “Despesa registrada” e atualizar a lista autorizada. Em período fechado, manter o formulário e explicar o bloqueio. | OperationReceipt e [ADR-042](../adr/ADR-042.md). Preservar a data informada. |
| Conexão perdida após envio | Mostrar “Salvamento não confirmado” e “Verificar salvamento”. Não criar segunda despesa. | GetWriteOutcome da [PB-01](../contracts/01-gravacoes.md). Resultado inconclusivo mantém a pendência. |

## Fluxo 2 · Responder a chamado no portal

O [administrador geral](../adr/ADR-345.md) abre um protocolo da lista única. Exibir situação, histórico autorizado e campo “Resposta ao usuário”. A ação principal é “Enviar resposta”. Manter “Notas internas” em área separada com campo e ação próprios. Nunca transportar texto de uma área para outra. Não exigir atribuição ou revisor.

| Estado | Apresentação e ação | Contrato |
|---|---|---|
| Carregando ou sem acesso | Limpar o conteúdo do protocolo anterior. Descartar respostas tardias. Em recusa, voltar à lista autorizada. | [PB-20](../contracts/20-solicitacoes.md). Validar sessão, papel, protocolo, tipo e situação. |
| Texto vazio | Anunciar “Escreva uma resposta para enviar.” e manter foco no campo. | Validar também no servidor. Nota interna não preenche a mensagem pública. |
| Enviando | Bloquear um segundo envio da mesma intenção. | ReplyToTicket envia protocolo, chave e texto. Não incluir dados do workspace financeiro. |
| Resultado | Anunciar “Resposta enviada” e mostrar a mensagem uma vez. Se a conexão cair, mostrar “Envio não confirmado” e “Verificar envio”. | Consultar GetReplyOutcome. Se a falha for definitiva, permitir revisão e novo envio explícito apenas com autorização vigente. |

## Evidência e pendências

Os complementos da PB-06 e da PB-20 são especificações documentais para estes fluxos. Permanecem pendentes os limites de texto, a validação visual em tema escuro, os testes de teclado e leitor de tela e a conferência dos demais fluxos do [mapa](../contracts/COVERAGE.md). Nenhum teste de interface foi executado.

**Histórico · 30/12/2026.** Proposta inicial para os dois clientes. O proprietário aprovou a opção B. Conferir a passagem entre os dois tamanhos com erro visível, campo em edição e ação de envio pendente. Redimensionar não envia, reinicia ou fecha a tarefa.
