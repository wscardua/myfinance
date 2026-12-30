# PB-26 — Classificação em lote com pendências

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 05](../features/FEATURE-05.md) permite classificar e reclassificar lançamentos em lote. A [FEATURE 21](../features/FEATURE-21.md) exige confirmação das sugestões selecionadas e mantém a classificação manual disponível. A [questão 5](../features/PENDING.md) preserva direção, valor e situação de cada lançamento. O servidor revalida as permissões item a item.

| Opção | Quando há itens impedidos | Consequência |
|---|---|---|
| A · Exigir o lote completo | Aguardar a resolução de todos os impedimentos da seleção original. | Uma decisão para o lote inteiro. Um único conflito pode atrasar os demais. |
| B · Confirmar os aptos | Apresentar os itens aptos e pedir confirmação explícita desse conjunto. | Permite avançar com parte do lote. Exige distinguir claramente o que mudou e o que ficou pendente. |

## Decisão aprovada · 30/12/2026

**Opção B.** Se 18 de 20 despesas puderem receber a categoria escolhida, oferecer “Classificar 18 despesas” ou voltar à seleção. Manter as outras duas inalteradas. Se uma das 18 mudar antes da gravação, interromper a operação inteira e renovar a revisão. Nunca reduzir o conjunto silenciosamente.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Aplicar os [tipos comuns](04-compatibilidade.md) e a [validação de propostas da IA](../adr/ADR-046.md). Campos obrigatórios salvo indicação contrária.

- PreviewClassification recebe 1 · workspace_id string UUID e 2 · items lista não vazia de ClassificationItem. Cada item contém 1 · transaction_id string UUID, 2 · precondition [EditPrecondition](02-conflitos.md), 3 · category_id string UUID e 4 · proposal_id string UUID opcional para sugestão da IA. Recusar IDs duplicados e validar a seleção explícita, sem expandir filtros. Validar a proposta e sua correspondência com o item e a categoria quando informada.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp e 3 · results lista de resultados por posição de entrada com 1 · index uint32 e 2 · status enum. Distinguir apto, conflito, categoria incompatível e indisponível. Para itens sem acesso, usar indisponível sem repetir dados privados. Bloquear o lote se o acesso ao espaço não puder ser validado.
- ConfirmClassification recebe 1 · context [WriteContext](06-operacoes.md) e 2 · preview_id string UUID. Vincular a prévia ao usuário, workspace, itens aptos, versões, categorias e propostas exatas. Exigir ao menos um item apto. Mudança de seleção exige outra prévia. Revalidar o conjunto confirmado na gravação. Se expirar ou mudar, recusar a operação e renovar a revisão. Em perda de acesso, retirar conteúdo protegido.
- Aplicar o conjunto confirmado em uma transação. Preservar valores liquidados, moedas, datas, natureza e separação entre previsto e realizado. Excluir do fluxo descritivo qualquer correção que altere partidas, conforme o [ADR-024](../adr/ADR-024.md). Reprocessar indicadores afetados segundo o [ADR-023](../adr/ADR-023.md). Retornar 1 · batch_id string UUID e 2 · applied_count uint32. Recuperar o recibo conforme a [PB-01](01-gravacoes.md) após perda de resposta.

### Persistência e verificações previstas

Em financial.classification_previews, usar id UUID primário, workspace_id e user_id UUID obrigatórios, expires_at TIMESTAMPTZ obrigatório indexado para descarte e unicidade por espaço e id. Em classification_preview_items, persistir apenas os itens aptos. Usar chave composta por espaço, prévia e lançamento, com versão BIGINT positiva, categoria UUID e proposta UUID opcional. Preservar o histórico de categoria anterior e nova, autoria, data e lote após descarte da prévia.

Alterar um dos 18 itens aptos antes da confirmação e conferir que nenhum deles foi gravado. Tornar apto um item antes impedido e verificar que ele continua fora do conjunto confirmado. Verificar uma seleção parcialmente apta, uma seleção sem itens aptos, uma categoria arquivada após a prévia, uma sugestão recusada e uma revogação antes da gravação. Confirmar que repetir a intenção após desconexão não duplica alterações nem cria movimentações.
