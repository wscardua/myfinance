# PB-24 — Prévia de mesclagem de categorias e fornecedores

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 05](../features/FEATURE-05.md) prevê mesclagem de categorias. A [FEATURE 06](../features/FEATURE-06.md) exige confirmação específica para unir fornecedores. Preservar os vínculos históricos, a descrição original e as permissões de cada recurso. A [PB-23](23-cadastros.md) separa a mesclagem da edição comum.

| Opção | Antes da confirmação | Consequência |
|---|---|---|
| A · Confirmação direta | Exibir origem e destino. Validar dependências no envio. | Uma chamada de escrita. O usuário pode descobrir impedimentos só ao confirmar. |
| B · Prévia obrigatória | O servidor calcula o impacto autorizado e identifica impedimentos antes de habilitar a confirmação. | Uma consulta adicional e uma referência temporária. Permite revisar o alcance e detectar mudanças antes da gravação. |

## Decisão aprovada · 30/12/2026

**Opção B.** Mostrar qual cadastro permanecerá ativo, quantos vínculos serão consolidados e quais escolhas exigem revisão. Por exemplo, se dois fornecedores tiverem categorias padrão diferentes, explicitar que prevalecerá a do destino para usos futuros. Permitir desistir sem alterar os cadastros.

### Contrato aprovado

Chamadas unárias de Financial para usuário autenticado no desktop. Usar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

- PreviewCategoryMerge e PreviewSupplierMerge recebem 1 · workspace_id, 2 · source_id e 3 · target_id, strings UUID. Exigir dois registros ativos distintos do mesmo tipo e espaço. Validar acesso sobre ambos e sobre cada vínculo afetado antes de revelar contagens. Bloquear categorias de direções diferentes, ciclos ou mudanças de hierarquia sem solução definida.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · affected_count int64 não negativo de vínculos distintos e 4 · warnings lista de códigos de impacto. Vincular a prévia ao usuário, espaço, método, par ordenado, versões e dependências. A prévia não altera o histórico.
- ConfirmCategoryMerge e ConfirmSupplierMerge recebem 1 · context WriteContext da [PB-06](06-operacoes.md) e 2 · preview_id string UUID após confirmação explícita. Revalidar autorizações e impacto na mesma transação da gravação. Se a prévia expirou ou mudou, devolver FAILED_PRECONDITION e exigir nova prévia e confirmação. Negar acesso revogado sem expor vínculos ou contagens.
- Consolidar consultas pelo destino, preservar a identificação de origem e impedir novos usos diretos da origem. Contar cada movimentação uma vez por identidade, inclusive quando compras distintas têm valores iguais. Preservar valores liquidados e permissões documentais. Retornar 1 · target_id e 2 · merge_id, strings UUID. Em reconexão aplicar a [PB-01](01-gravacoes.md) antes de solicitar outra prévia.

### Persistência

Em Financial, separar category_merge_previews e supplier_merge_previews dos registros definitivos category_merges e supplier_merges. Usar id UUID primário, workspace_id, user_id, source_id e target_id UUID obrigatórios e referências compostas por espaço. Nas prévias, guardar versões BIGINT e referência ao impacto calculado, indexar expires_at TIMESTAMPTZ e descartar ao vencer. No registro definitivo manter user_id e confirmed_at TIMESTAMPTZ obrigatórios, unicidade por espaço e origem e índice por espaço e destino, independentemente da expiração da prévia. Impedir ciclos também em confirmações concorrentes.

### Verificações previstas

Simular desistência, novo vínculo após a prévia, perda de acesso, confirmações concorrentes em sentidos opostos e repetição após perda da resposta. Conferir que uma confirmação válida produz uma única consolidação e mantém duas compras legítimas de mesmo valor.
