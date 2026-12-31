# UX-06 — Revisão de importações com pendências

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao revisar uma importação manual de CSV ou XLSX com pendências, como localizar os registros que exigem atenção? O [ADR-289](../adr/ADR-289.md) já permite corrigir antes, confirmar somente os aptos independentes ou cancelar.

| Opção | Primeira visualização | Benefício e risco |
|---|---|---|
| A · Ordem do arquivo | Exibir a situação de cada linha na sequência original. | Facilita comparar com a planilha. Erros semelhantes podem ficar em páginas distantes. |
| B · Pendências por motivo | Abrir um resumo dos problemas e permitir consultar as linhas de cada grupo ou o arquivo inteiro. | Facilita encontrar problemas recorrentes. Exige contagens consistentes entre páginas e acesso direto à origem. |

![Comparação da ordem original com pendências agrupadas por motivo](06-revisao-importacao.png)

**Opção B aprovada em 30/12/2026.** No [exemplo](06-revisao-importacao.svg), quatro linhas antecedem a [abertura da conta](05-saldo-inicial.md), duas têm valor inválido e duas dependem de outras linhas. Revisar os 92 aptos abre a confirmação explícita do escopo e da quantidade. As oito pendências continuam disponíveis para [correção](../adr/ADR-290.md).

## Fluxo e contrato aprovados

- Ao abrir um grupo, mostrar linha de origem, todos os motivos e campos corrigíveis. Manter a ordem original dentro do grupo. Permitir voltar ao resumo pelo teclado, recuperando o foco. Não aplicar correções em massa.
- Na [PB-07](../contracts/07-importacoes.md), usar 7 · groups repeated ImportIssueGroup em ImportPreview, com 1 · primary_reason string e 2 · count int64 positivo. Acrescentar 5 · primary_reason string opcional em GetImportPreview para filtrar a lista paginada. Vincular o cursor ao filtro e à versão. Os totais continuam globais.
- O servidor atribui um motivo principal por linha pendente com problema. Priorizar a inconsistência própria sobre dependências secundárias e manter os demais motivos no detalhe. A soma dos grupos deve coincidir com inconsistentes mais bloqueados. Filtrar a visualização preserva o escopo da confirmação.
- Verificar lote com várias páginas, múltiplos motivos por linha, perda de acesso, nenhum apto e alteração da abertura durante a revisão. Se a composição mudar, exigir nova prévia mesmo com a mesma quantidade. Na retomada, separar o histórico já efetivado.

**Histórico · 30/12/2026.** Aprovada a opção B para CSV e XLSX manuais. A ordem original permanece disponível em “Ver todas as linhas”.
