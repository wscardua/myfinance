# PB-07 — Confirmação de importações por lote

**Opção B aprovada** · v1.3 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 17](../features/FEATURE-17.md) permite importar CSV e XLSX manualmente. O [ADR-289](../adr/ADR-289.md) exige confirmação explícita do escopo e da quantidade, inclusive na importação parcial. A decisão trata de como identificar exatamente os registros revisados quando a prévia ocupa várias páginas.

| Opção | Pedido de confirmação | Consequência |
|---|---|---|
| A · Lista de linhas | O cliente envia identificadores e versões de todas as linhas aptas da seleção revisada. | Explicita cada item no pedido. Exige percorrer a seleção inteira e aumenta o tamanho da mensagem em lotes extensos. |
| B · Prévia versionada | O cliente envia a referência da prévia, o escopo e a quantidade confirmada. O servidor mantém a composição exata. | Mantém o pedido pequeno. Exige preservar a composição e invalidar a prévia quando os dados relevantes mudarem. |

## Decisão aprovada · 30/12/2026

**Opção B.** Vincular a confirmação ao conjunto exato de linhas, suas revisões, dependências e configuração de interpretação. Uma substituição de linha exige nova revisão mesmo quando a quantidade permanece igual. A prévia não produz lançamentos.

### Contrato aprovado

Chamadas unárias de ImportsService. O servidor deriva o usuário da sessão e revalida workspace, lote, contas e demais recursos. Campos obrigatórios salvo indicação contrária.

| Mensagem ou RPC | Campos numerados | Resultado |
|---|---|---|
| GetImportPreview | 1 · workspace_id e 2 · batch_id strings UUID, 3 · page PageRequest opcional, 4 · preview_version int64 obrigatório após a primeira página, 5 · primary_reason string opcional | Devolver ImportPreview. Usar a [PB-03](03-paginacao.md) sem misturar versões entre páginas. |
| ImportPreview | 1 · version int64 positivo, 2 · eligible, 3 · inconsistent e 4 · blocked int64 não negativos, 5 · rows repeated ImportRow, 6 · page PageInfo, 7 · groups repeated ImportIssueGroup | Contagens exclusivas do escopo pendente. Mostrar separadamente os registros já efetivados no histórico do lote. |
| ImportIssueGroup | 1 · primary_reason string, 2 · count int64 positivo | Um grupo por código principal presente na prévia. |
| ImportRow | 1 · row_id string UUID, 2 · source_line int64 positivo, 3 · status string, 4 · reasons repeated string | O primeiro motivo é o principal quando houver pendência. Identificar a linha e os motivos seguros. A posição serve à conferência visual. |
| ConfirmImport | 1 · context WriteContext da [PB-06](06-operacoes.md), 2 · batch_id string UUID, 3 · preview_version int64 positivo, 4 · scope enum, 5 · confirmed_count int64 positivo | Retornar ImportAcceptance. Escopos UNSPECIFIED = 0 inválido, ALL = 1 para todos os pendentes aptos sem bloqueios, ELIGIBLE_ONLY = 2 para apenas os aptos independentes. |
| ImportAcceptance | 1 · batch_id e 2 · job_id strings UUID, 3 · preview_version int64 positivo | Confirmar aceitação para processamento. Acompanhar a [tarefa](../data-model/18-filas.md) e consultar o lote para verificar efeitos. |

- Na [UX-06](../ux/06-revisao-importacao.md), o servidor escolhe um motivo principal por linha inconsistente ou bloqueada, priorizando erros próprios sobre dependências secundárias. Preservar a escolha na mesma versão. Exibir todos os motivos seguros no detalhe. Linhas aptas ficam fora dos grupos. A soma de count deve ser igual a inconsistent + blocked.
- Filtrar somente rows por primary_reason. Manter groups e totais da prévia autorizada inteira em todas as páginas. Ordenar por source_line e row_id. Vincular o cursor à versão e ao filtro. Reiniciar a paginação ao mudar de grupo, mantendo a versão. O filtro não restringe ConfirmImport. Mostrar a quantidade e o escopo globais antes de confirmar.
- Na [UX-05](../ux/05-saldo-inicial.md), incluir a abertura da conta entre as dependências da prévia. Para data anterior ao início do controle, informar BEFORE_OPENING em reasons e manter a linha inconsistente até revisão. Bloquear dependências incertas. A data da própria abertura não dispara esse motivo. Alterar a abertura invalida a prévia afetada. Revalidar no worker e preservar os [períodos fechados](29-fechamento.md).
- Verificar a intenção original antes de validar uma nova confirmação. Uma repetição autorizada do mesmo pedido retorna a aceitação original. Se a resposta se perder, consultar o resultado no domínio conforme a [PB-01](01-gravacoes.md). Para ConfirmImport, SUCCEEDED confirma a aceitação e resource_id identifica a tarefa autorizada. Consultar o lote para saber quais linhas foram efetivadas.
- Recusar prévia alterada com ABORTED e PREVIEW_CHANGED. Bloquear quantidade divergente, nenhum apto ou dependência incerta no escopo selecionado. Oferecer correção ou cancelamento antes de efetivar. Não acrescentar linhas que se tornem aptas depois da confirmação.
- Revalidar o escopo no worker. Suspender o grupo afetado por mudanças e preservar efeitos já confirmados. Respeitar a [atomicidade de cada grupo indivisível](../adr/ADR-160.md). Retomar apenas pendências e exigir nova confirmação das [correções](../adr/ADR-290.md).
- No reenvio, separar [linhas novas](../adr/ADR-291.md) em outra prévia. Revisar correspondências incertas. Tratar [divergências em registros efetivados](../adr/ADR-292.md) sem sobrescrever o histórico.

### Complemento físico aprovado

Em Financial, aplicar as [chaves compostas por workspace](../data-model/01-chaves.md). UUIDs, versões BIGINT positivas e estados TEXT controlados são obrigatórios salvo indicação contrária.

| Tabela | Integridade e acesso |
|---|---|
| import_batches | id, workspace_id, versão atual e estado. Preservar total original e vínculo com a configuração aplicada. |
| import_row_versions | Chave por workspace, lote, row_id e versão. Preservar referência à evidência, linha de origem, autoria e correções. Indexar por lote e estado. |
| import_preview_items | Chave por workspace, lote, versão da prévia e row_id. Referenciar a revisão exata da linha, sua classificação e o grupo dependente quando houver. Guardar reasons TEXT[] com códigos seguros e primary_reason TEXT igual ao primeiro código para inconsistentes e bloqueadas, nulo para aptas. Indexar (workspace_id, batch_id, preview_version, primary_reason, source_line, row_id) com source_line BIGINT positivo da revisão. |
| import_confirmations | Unicidade por workspace, usuário, método e chave da intenção. Registrar a prévia, o escopo, a quantidade, a identidade do pedido e o job_id atomicamente. Impedir duas aceitações simultâneas da mesma seleção. Consultar a intenção nesta tabela sem criar uma operação monetária para a aceitação. |
| import_row_effects | Identificar a linha original e a operação resultante no mesmo workspace. Registrar o vínculo na mesma transação dos efeitos financeiros. Impedir nova efetivação da mesma origem em retomadas e conferir correspondências entre lotes antes da gravação. |

Restringir leitura aos recursos autorizados e preservar a evidência conforme as políticas de retenção. Não copiar linhas privadas para o histórico da fila.

### Verificação prevista

No exemplo da UX-06, conferir 92 aptas, 6 inconsistentes e 2 bloqueadas. Uma das quatro linhas anteriores à abertura também tem valor inválido. Com a abertura como motivo principal dessa linha, os grupos continuam em 4, 2 e 2. Filtrar o grupo de quatro em duas páginas e verificar que a confirmação parcial ainda apresenta as 92 aptas. Recusar o cursor ao trocar de filtro.

Em outro lote de 100 linhas, apresentar 90 aptas, 6 inconsistentes e 4 bloqueadas. Trocar uma apta por outra antes da confirmação e rejeitar a prévia anterior apesar do total idêntico. Após nova revisão, confirmar as 90. Simular perda de resposta e recuperar a mesma tarefa. Conferir que o lote permanece parcial com dez pendências e que corrigir uma delas não repete as demais.

Interromper o worker após a confirmação de um grupo e antes da atualização do progresso. Na retomada, conferir os efeitos por origem, preservar o grupo já gravado e processar somente os grupos restantes ainda autorizados da seleção original.
