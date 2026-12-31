# UX-02 — Densidade visual de listas e formulários

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

A [UX-01](01-area-de-trabalho.md) mantém a lista ao lado da tarefa quando houver espaço. A biblioteca [compartilhada](../adr/ADR-237.md) precisa conciliar a comparação de muitas linhas com a revisão cuidadosa de valores e mensagens.

| Opção | Composição | Benefício e risco |
|---|---|---|
| A · Espaçamento uniforme | Usar a mesma altura de referência nas linhas e nos campos. | Ritmo visual constante. Listas longas exigem mais rolagem. |
| B · Espaçamento por tarefa | Aproximar linhas simples de consulta e dar mais espaço a campos, erros e ações. | Facilita comparar registros e revisar informações antes de enviar. Linhas excessivamente estreitas podem dificultar seleção e leitura. |

![Comparação de duas listas de lançamentos em tema claro e duas respostas de suporte em tema escuro. A alternativa B acomoda seis linhas em vez de cinco e separa melhor os campos de envio.](02-densidade.png)

**Opção B aprovada em 30/12/2026.** Usar a mesma regra nos dois clientes. A lista de chamados também pode ser compacta. O formulário de despesa também recebe mais espaço. Os temas da figura são exemplos independentes da densidade. Ambos os clientes preservam [Claro, Escuro e Sistema](../adr/ADR-238.md).

## Parâmetros de referência para o protótipo

| Elemento | A | B |
|---|---|---|
| Registro com uma linha de texto | 48 px | 40 px |
| Campo ou botão principal | 48 px | 48 px |
| Intervalo entre grupos de campos | 12 px | 20 px |
| Texto da lista e do formulário | 16 px | 16 px |

Tratar alturas como mínimas. Manter alvos acessíveis, quebra de texto, espaço para erros e foco visível. Expandir linhas com conteúdo longo ou ações adicionais. Preservar [ordem e zoom](../adr/ADR-351.md) mesmo quando o painel ocupar toda a área. Os números orientam o desenho inicial e podem ser ajustados após os testes.

- **Desktop.** Alinhar números pela direita e usar algarismos tabulares, sinal e moeda. A figura exemplifica uma consulta após “Mostrar valores”. Com [privacidade ativa](../adr/ADR-265.md), substituir os valores por uma máscara uniforme neutra e anunciar “Valor oculto”, sem indicar sinal ou magnitude pela cor.
- **Portal.** Destacar o protocolo e o destinatário da resposta pública. Manter a ação de envio no mesmo grupo do texto. Abrir [notas internas](../adr/ADR-339.md) em área separada, sem reutilizar o conteúdo da resposta.
- **Componentes.** Preservar o [azul nas ações, verde e vermelho nos valores com sinal](../adr/ADR-240.md). Adotar a densidade pelo tipo do componente. A decisão não cria nova preferência por dispositivo, escrita no servidor ou alteração dos contratos [PB-06](../contracts/06-operacoes.md) e [PB-20](../contracts/20-solicitacoes.md).

## Verificações previstas

Percorrer as duas tarefas por teclado e leitor de tela. Aumentar o zoom com erro de valor visível. Conferir que o texto longo de uma resposta e a ação de envio permanecem acessíveis. Comparar os mesmos exemplos nos dois temas e verificar se o estado oculto continua protegido. A figura é um estudo estático, sem validação funcional.

**Histórico · 30/12/2026.** A opção B foi aprovada para os dois clientes. A comparação em PNG preserva o [desenho vetorial original](02-densidade.svg).
