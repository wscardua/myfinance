# PB-36 — Exclusão de compras do aprendizado em lote

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-108](../adr/ADR-108.md) permite excluir uma compra do aprendizado pessoal sem apagar o lançamento. O [ADR-109](../adr/ADR-109.md) permite rever cada escolha em Minhas Memórias. A decisão trata de aplicar essa restrição a várias compras já identificadas no mesmo workspace.

| Opção | Ação | Consequência |
|---|---|---|
| A · Uma compra por vez | Manter apenas a ação individual. | Facilita conferir cada escolha. Exige repetir a ação em despesas excepcionais de uma viagem, por exemplo. |
| B · Seleção explícita | Permitir marcar várias compras e confirmar juntas as exclusões pessoais. | Reduz a repetição. Exige mostrar a seleção exata e revalidar cada compra antes de aplicar. |

## Decisão aprovada · 30/12/2026

**Opção B.** Permitir selecionar despesas de uma viagem para que deixem de influenciar sugestões de hábitos. Manter as despesas em saldos, orçamentos, relatórios e análises solicitadas. A restrição vale apenas para o usuário atual. Não estender a compras futuras, a itens fora da seleção ou a outros membros.

Manter individual a ação de desfazer, sujeita às [suspensões](../adr/ADR-106.md) e à [autorização de compras compartilhadas](../adr/ADR-110.md). Excluir do aprendizado não altera a compra nem apaga o histórico financeiro.

### Contrato aprovado

Chamadas unárias de Intelligence no desktop autenticado. Consultar Financial pelo contrato público. Aplicar os controles da [MD-15](../data-model/15-memorias.md).

- PreviewLearningExclusions recebe 1 · workspace_id string UUID e 2 · purchase_ids lista explícita não vazia de UUID distintos. Rejeitar filtros como substitutos de identificadores. Revalidar acesso por compra e identificar a mesma compra após [reimportação](../adr/ADR-107.md). Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp e 3 · items lista com 1 · purchase_id string UUID e 2 · status enum. Distinguir novas exclusões das já existentes. Se o acesso for insuficiente, recusar sem expor compras privadas.
- ConfirmLearningExclusions recebe 1 · workspace_id string UUID, 2 · preview_id string UUID e 3 · intent_key string. Vincular a prévia ao usuário, espaço, seleção e versões consultadas. Revalidar acesso, versões e escolhas. Uma mudança exige nova revisão. Gravar as restrições selecionadas em uma transação. Retornar 1 · receipt_id string UUID e 2 · excluded_count uint32 de novas exclusões. Repetir a mesma intenção recupera o recibo autorizado conforme a [PB-01](01-gravacoes.md).
- Impedir imediatamente o uso das fontes excluídas e dos resultados dependentes. Reavaliar padrões em segundo plano sem liberar sugestões antigas durante a espera. Revalidar também antes de entregar resultados ou explicações preparados anteriormente.

### Persistência e verificações previstas

Registrar uma escolha por workspace, usuário e identidade estável da compra em intelligence.learning_exclusions. Usar chave composta pelos três UUID, versão BIGINT positiva e instante TIMESTAMPTZ. Em intelligence.learning_exclusion_previews, usar id UUID primário, workspace_id e user_id UUID obrigatórios, referências às compras e versões selecionadas e expires_at TIMESTAMPTZ obrigatório indexado para descarte. Vincular o recibo à intenção por usuário, espaço e método. Recusar reutilização da chave com outra seleção. Preservar as escolhas individuais após descarte da prévia.

Preparar uma sugestão antes da confirmação e tentar entregá-la depois. Recusar o resultado dependente mesmo se a reavaliação estiver na fila. Verificar que outro membro autorizado mantém suas escolhas sobre a compra compartilhada.

Selecionar três compras e deixar uma quarta fora. Conferir que apenas as três deixam de influenciar o aprendizado do solicitante. Reimportar uma delas, revogar acesso antes de confirmar outro grupo e repetir uma confirmação após desconexão. Desfazer uma exclusão individual e conferir que as restrições de suspensão permanecem.

## Painel de personalização · [UX-18](../ux/18-personalizacao.md) · 31/12/2026

Chamadas de Intelligence. Derivar o usuário da sessão e revalidar o acesso ao espaço em cada leitura e alteração. Não permitir escolher outro titular.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetPersonalizationControls | 1 · workspace_id string UUID | Retornar 1 · suggestions e 2 · learning do tipo ControlState. |
| ControlState | 1 · control enum, 2 · enabled bool com presença obrigatória, 3 · version int64 positiva, 4 · changed_at Timestamp opcional | Distinguir PROACTIVE_SUGGESTIONS e PERSONAL_LEARNING. Não inferir um estado a partir do outro. |
| SetPersonalizationControl | 1 · workspace_id string UUID, 2 · control enum, 3 · enabled bool com presença obrigatória, 4 · expected_version int64 positiva, 5 · intent_key string | Alterar somente o controle indicado e devolver seu ControlState confirmado. Rejeitar controle indefinido. |

Recuperar a intenção original conforme a [PB-01](01-gravacoes.md). Em caso de conflito, renovar a consulta e preservar o outro controle. Em resposta perdida, consultar o resultado antes de repetir. Descartar respostas de outro espaço ou versão anterior. Não abrir novo intervalo para suspensão já ativa. Aplicar a persistência da [MD-15](../data-model/15-memorias.md).

Antes de liberar sugestões, revalidar a [pausa](../adr/ADR-104.md), inclusive para tarefas em andamento. Antes de aprender com uma atividade, verificar os [intervalos de suspensão](../adr/ADR-105.md) e as permissões das fontes. A retomada não reapresenta sugestões acumuladas nem reinclui atividades excluídas. Preservar alertas configurados, pedidos diretos e preferências explícitas.

**Verificações previstas.** Conferir as quatro combinações no mesmo espaço, alterações simultâneas de controles diferentes, troca de espaço, repetição de intenção e tarefa iniciada antes da pausa. Reimportar uma compra ocorrida durante a suspensão e outra cujo primeiro registro ocorreu no intervalo. Ambas permanecem excluídas do aprendizado pessoal.

### Minhas Memórias · [UX-40](../ux/40-memorias.md) aprovada em 31/12/2026

Estas chamadas de Intelligence removem padrões inferidos. PreviewLearningExclusions e ConfirmLearningExclusions continuam tratando apenas das compras excluídas do aprendizado. Ações individuais permanecem disponíveis pelo [ADR-098](../adr/ADR-098.md).

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| ListPersonalMemories | 1 · workspace_id string UUID, 2 · category enum, 3 · state enum, 4 · scope enum e 5 · query string opcionais e 6 · page PageRequest opcional | Derivar usuário da sessão, filtrar antes de paginar conforme a [PB-03](03-paginacao.md). Retornar 1 · items lista de MemorySummary e 2 · page_info PageInfo. Validar cada origem antes de mostrar dados derivados. |
| MemorySummary | 1 · memory_id string UUID, 2 · version int64 positiva, 3 · kind enum, 4 · scope enum, 5 · purpose string, 6 · authorized_origin string, 7 · batch_eligible bool, 8 · summary string | Diferenciar padrão inferido de preferência confirmada. Só habilitar o lote para padrões pessoais inferidos do espaço atual. |
| PreviewMemoryDeletion | 1 · workspace_id string UUID, 2 · selected lista de pares com 1 · memory_id string UUID e 2 · expected_version int64 positiva, 3 · action enum | Exigir lista não vazia, sem repetições. Aceitar DELETE ou DELETE_AND_BLOCK. Recusar filtros como seleção. Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · selected lista de MemorySummary e 4 · block_scopes lista de finalidades e contextos autorizados. |
| ConfirmMemoryDeletion | 1 · workspace_id e 2 · preview_id strings UUID, 3 · intent_key string | Vincular a prévia à sessão autorizada do titular, espaço, seleção, versões, fontes e ação. Retornar 1 · operation_id string UUID e 2 · deleted_count uint32. |

- Não pré-selecionar memórias ou estender a seleção a resultados futuros. Mostrar cada item e a quantidade antes da confirmação. Ao trocar de espaço, limpar a seleção e descartar respostas antigas. Rever a prévia após qualquer mudança na seleção ou no tipo de ação.
- Em DELETE, não criar bloqueios. Em DELETE_AND_BLOCK, mostrar previamente o alcance de cada bloqueio do [ADR-099](../adr/ADR-099.md). Não ampliar escopos ambíguos. Remover um bloqueio depois não recupera a memória.
- Revalidar titularidade, autorização das fontes, versões, classificação e prazo. Se uma memória tiver sido confirmada, modificada ou se tornar inacessível, não aplicar parte alguma. Solicitar nova revisão sem expor referências restritas.
- Usar a [MD-15](../data-model/15-memorias.md) e a [PB-01](01-gravacoes.md) para gravar o conjunto e recuperar um recibo autorizado sem repetir efeitos. Rejeitar reuso da chave para conteúdo diferente. Impedir imediatamente sugestões e explicações dependentes, inclusive em tarefas já iniciadas.
- Conferir seleção de três entre quatro padrões, perda de acesso a uma fonte entre prévia e confirmação, repetição após desconexão, tentativa de incluir memória global, recriação por reimportação e remoção posterior do bloqueio. Preservar as decisões de outros membros.
