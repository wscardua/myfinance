# PB-03 — Paginação e estabilidade das listas

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [ARQ-03](../architecture/ARQ-03-grpc.md) prevê cursores para listas extensas. Em “Minhas solicitações”, o [ADR-321](../adr/ADR-321.md) exige carregamento progressivo sem duplicar protocolos. O [ADR-322](../adr/ADR-322.md) preserva a posição de leitura até o usuário pedir as novidades. A decisão trata de como manter a ordem entre consultas quando registros mudam.

| Opção | Organização | Consequência |
|---|---|---|
| A · Ordem fixa em todas as listas paginadas | Guardar temporariamente a sequência de identificadores de cada consulta. | Facilita repetir páginas. Aumenta a escrita e o armazenamento até para históricos com ordenação imutável. |
| B · Ordem fixa conforme a necessidade | Preservar a sequência quando mudanças puderem deslocar itens e a tela exigir estabilidade. Nas demais listas, continuar a partir da última chave de ordenação. | Reduz o estado mantido no servidor. Exige declarar e verificar a garantia de cada operação. |

## Decisão aprovada · 30/12/2026

**Opção B.** Preservar a sequência apenas nas listas que exigem estabilidade diante de alterações. Usar mensagens comuns em finance.common.v1. O serviço define a garantia da lista. O cursor é opaco e não concede acesso. Cada chamada unária revalida a sessão, o escopo e os recursos conforme a [REV-04](../architecture/REVIEW.md).

| Mensagem | Campo | Tipo e presença |
|---|---|---|
| PageRequest | 1 · page_size | int32 opcional positivo. Aplicar o padrão da operação quando ausente e rejeitar valores acima do limite documentado. |
| PageRequest | 2 · cursor | string opcional. Omitir na primeira consulta. |
| PageInfo | 1 · next_cursor | string opcional. Omitir ao esgotar a sequência autorizada. |
| PageInfo | 2 · total_count | int64 opcional não negativo. Obrigatório em Minhas solicitações. Contar apenas itens autorizados da seleção. |

- Vincular o cursor ao usuário, escopo, operação, filtros, ordenação e tamanho efetivo da página. Rejeitar parâmetros incompatíveis com INVALID_ARGUMENT. Para cursor expirado, devolver FAILED_PRECONDITION com CURSOR_EXPIRED e permitir reinício. Não registrar filtros privados nem o cursor em logs.
- Em históricos com chave imutável, ordenar por instante e UUID como desempate. Consultar estritamente após a última chave retornada, na direção da lista. Documentar que inclusões anteriores à posição já percorrida aparecem ao atualizar. Usar índice por escopo e chave de ordenação.
- Em Minhas solicitações, fixar a ordem pela [última atualização visível ao autor](../adr/ADR-320.md) e pelo identificador. Guardar apenas referências ordenadas. Revalidar a autoria inclusive para totais e remover imediatamente itens revogados, inclusive das páginas já exibidas e dos totais. Continuar pela última posição examinada, sem renumerar a seleção quando um item perder acesso. Novidades atualizam os indicadores. “Ver atualizações” inicia nova seleção com os filtros ativos. Ignorar respostas anteriores e não marcar mensagens como lidas.
- Não manter uma transação aberta entre páginas. Em falha de rede, repetir a leitura pelo último cursor confirmado e descartar protocolos já incorporados. A ordenação estável não substitui as regras de consistência de saldos, exportações ou simulações.

### Complemento físico aprovado para listas estáveis

No PostgreSQL do domínio responsável, manter uma seleção temporária com id UUID primário, autor UUID, escopo, operação, referência dos parâmetros e vencimento TIMESTAMPTZ obrigatórios. Indexar o vencimento para descarte. Vincular os itens por chave estrangeira à seleção, com posição BIGINT positiva e identificador UUID obrigatórios. Exigir chave primária por seleção e posição e unicidade por seleção e item. Eliminar as referências ao expirar a seleção. Não copiar mensagens nem descrições. Definir limites de duração e volume antes da implementação e medir o custo conforme [L13](../architecture/GAPS.md).

### Verificação prevista

Carregar dois protocolos de uma seleção de quatro. Atualizar o quarto enquanto o usuário lê a primeira página. Conferir que a página seguinte ainda inclui o quarto protocolo uma única vez. Repetir com perda de acesso ao terceiro e verificar sua remoção do total e dos resultados. Ao solicitar as novidades, conferir a nova ordem sem alterar o estado de leitura.

Simular perda da resposta da segunda página. Repetir pelo cursor confirmado e conferir a ausência de duplicatas. Alterar os filtros enquanto a resposta anterior está em trânsito e ignorá-la. Se o cursor vencer, iniciar nova seleção sem misturar páginas.
