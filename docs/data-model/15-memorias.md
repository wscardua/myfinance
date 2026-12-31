# MD-15 — Memórias da IA e suas fontes

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-07](../architecture/ARQ-07-memory.md) separa preferências pessoais de apresentação e memórias derivadas de dados financeiros. Estas permanecem no workspace de origem. O usuário pode consultar, corrigir e excluir memórias em [Minhas Memórias](../adr/ADR-098.md). O servidor verifica o acesso à memória e às fontes antes de usar ou explicar uma sugestão, inclusive em tarefas em segundo plano.

## Decisão estrutural

Uma sugestão pode depender de várias compras, e uma compra pode sustentar mais de um padrão. Como localizar as memórias afetadas por uma correção, exclusão ou revogação de acesso?

| Opção | Organização | Consequência |
|---|---|---|
| A · Lista na memória | Guardar referências às fontes em um campo JSONB de cada memória. | Reduz o número de tabelas. Exige consultar e validar a estrutura interna para localizar dependências. |
| B · Vínculos individuais | Registrar cada relação entre memória e fonte em uma tabela própria, indexada nos dois sentidos. | Facilita localizar memórias afetadas e conferir a origem das sugestões. Exige manter os vínculos sincronizados e limpar referências obsoletas. |

## Decisão aprovada · 30/12/2026

**Opção B.** Registrar cada vínculo individualmente em memory_sources, com índices para consultar as fontes de uma memória e as memórias afetadas por uma fonte. Guardar apenas os identificadores e versões necessários à comprovação da origem. Consultar os dados pelo contrato do domínio responsável. Não copiar extratos, conversas ou documentos completos para a memória.

### Recorte físico aprovado

No schema intelligence, aplicar a [MD-01](01-chaves.md) às referências locais. Exigir usuário e workspace nos registros de aprendizado financeiro. As preferências pessoais globais de apresentação ficam separadas e admitem [exceções por workspace](../adr/ADR-095.md).

| Tabela | Dados e integridade |
|---|---|
| memories | id UUID, workspace_id UUID, user_id UUID, kind TEXT, state TEXT, version BIGINT, conteúdo estruturado, confiança quando aplicável, última validação e validade. Indexar por workspace, usuário, categoria e estado. |
| memory_sources | workspace_id UUID, memory_id UUID, memory_version BIGINT, source_domain TEXT, resource_kind TEXT, resource_id UUID, source_version TEXT. Impedir repetição do mesmo vínculo na versão. Indexar por memória e por recurso de origem dentro do workspace. |
| suggestion_blocks | Registrar apenas usuário, escopo, finalidade e contexto necessários ao [bloqueio opcional](../adr/ADR-099.md). A exclusão simples não cria um bloqueio permanente. |

- Ao atualizar uma memória, gravar conjuntamente a versão e seus vínculos. Exigir validação do domínio de origem quanto ao workspace, ao recurso e à versão. Rastrear evidências indiretas para que uma [exclusão do aprendizado](../adr/ADR-108.md) também alcance resultados derivados.
- Conforme o [ADR-093](../adr/ADR-093.md), impedir imediatamente o uso de fontes revogadas e das inferências e explicações dependentes. O índice auxilia a reavaliação em lote. A autorização atual é obrigatória mesmo antes do processamento dessa fila. Uma tarefa atrasada não pode restaurar uma memória descartada.
- Excluir a memória pessoal preserva os fatos financeiros e as regras compartilhadas. Aplicar a política de retenção aos vínculos. Preservar apenas o controle mínimo necessário para impedir que evidências antigas recriem o padrão. Distinguir esse controle da escolha explícita de bloquear novas sugestões.
- Revalidar o acesso antes de explicar a origem. Uma sugestão de alteração financeira continua sujeita à [prévia e confirmação](../adr/ADR-046.md).

Na [UX-18](../ux/18-personalizacao.md), manter em intelligence.personalization_controls a chave (workspace_id UUID, user_id UUID, control TEXT), enabled BOOLEAN, version BIGINT positiva e changed_at TIMESTAMPTZ. Versionar cada controle separadamente. Em intelligence.learning_suspensions, identificar cada intervalo por espaço, usuário e início TIMESTAMPTZ, com fim TIMESTAMPTZ opcional posterior ao início. Impedir sobreposição e mais de um intervalo aberto por usuário e espaço. Gravar a transição, a abertura ou fechamento do intervalo de aprendizado e o recibo na mesma transação. Pausar sugestões não cria intervalo de aprendizado.

Preservar intervalos encerrados para reprocessamentos. Aplicar a [regra das duas datas](../adr/ADR-106.md) à ocorrência e ao primeiro registro efetivo da compra. Se faltar informação para determinar a elegibilidade, manter a compra fora das inferências até esclarecer a origem.

A [PB-36](../contracts/36-aprendizado.md) mantém learning_exclusions com chave composta pelos UUID do workspace, usuário e compra identificada, versão BIGINT positiva e instante TIMESTAMPTZ. Em learning_exclusion_previews, indexar o vencimento para descarte. Exigir a escolha atual antes de usar qualquer fonte direta ou indireta, inclusive em tarefas iniciadas antes da confirmação.

### Verificações previstas

Uma sugestão de categoria depende de três compras. Ao excluir uma delas do aprendizado, suspender o padrão e reavaliá-lo com as evidências restantes. Se não forem suficientes, omitir a sugestão e preservar a escolha manual. A explicação não revela a compra retirada e nenhum lançamento é modificado.

Revogar o acesso a uma fonte enquanto uma tarefa prepara uma justificativa. Impedir a entrega do resultado dependente mesmo que a reavaliação ainda não tenha começado. Se o usuário excluir a memória, impedir a recriação pelo histórico anterior. Se também escolher bloquear sugestões, manter o bloqueio pessoal no contexto indicado, sem guardar cópia do conteúdo excluído.

### Descarte de padrões em lote · [UX-40](../ux/40-memorias.md) aprovada em 31/12/2026

- Em intelligence.memory_deletion_previews, manter id UUID primário, workspace_id e user_id UUID, seleção explícita de referências e versões, versões das dependências, ação e contextos de bloqueio revisados, expires_at TIMESTAMPTZ indexado. Não copiar conteúdo de memórias ou fontes. Invalidar após uso ou vencimento. O recibo da intenção é independente da prévia.
- Em intelligence.memory_discard_cutoffs, identificar por espaço, usuário e chave opaca do padrão. Manter o último corte de descarte TIMESTAMPTZ de forma monotônica. Não armazenar o texto excluído. Uma nova inferência exige evidências independentes posteriores ao corte. Reimportar um dado antigo não o torna evidência nova. Conservar o controle mínimo enquanto necessário para impedir a reconstrução.
- Na mesma transação, retirar as memórias selecionadas de uso, atualizar os cortes, registrar somente os bloqueios explicitamente confirmados em suggestion_blocks e gravar intenção e evento. Não remover bloqueios preexistentes. Respeitar a retenção por finalidade na eliminação de conteúdo e vínculos. O atraso da limpeza física não permite continuar usando o padrão.
- Não alterar learning_exclusions, preferências confirmadas, regras compartilhadas ou dados financeiros. Antes de entregar resultados pendentes, verificar as dependências novamente. Impedir que reprocessamentos restaurem versões removidas.
