# PB-08 — Conciliação de múltiplos movimentos

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 18](../features/FEATURE-18.md) e o [ADR-025](../adr/ADR-025.md) permitem alocações parciais e múltiplas entre evidências externas e movimentos internos. A automação inicial restringe-se a vínculos integrais de um para um com identificação externa estável, única e compatível. A decisão trata da confirmação de um conjunto revisado pelo usuário.

| Opção | Unidade de confirmação | Consequência |
|---|---|---|
| A · Um vínculo por chamada | Gravar cada alocação de forma independente. | Permite preservar avanços individuais. Se houver conflito no meio da sequência, o conjunto pode ficar parcialmente aplicado. |
| B · Um grupo por chamada | Gravar todas as alocações revisadas de um grupo na mesma transação. | Preserva a intenção conjunta. Um conflito exige revisar o grupo afetado e limitar seu tamanho para manter a transação curta. |

## Decisão aprovada · 30/12/2026

**Opção B.** Confirmar cada grupo revisado em uma única transação. Tratar como grupo os vínculos revisados em conjunto que compartilham evidências ou movimentos, inclusive por dependência indireta. Separar grupos independentes. Uma alocação parcial intencional continua permitida. Uma falha impede todos os efeitos do grupo enviado.

### Contratos aprovados

Usar chamadas unárias de ReconciliationService com os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

| Mensagem ou RPC | Campos numerados | Regra |
|---|---|---|
| Allocation | 1 · evidence_id e 2 · movement_id strings UUID, 3 · amount Money, 4 · evidence_version e 5 · movement_version int64 positivos | Identificar a evidência e o movimento na conta correspondente. Exigir valor positivo e versão coerente para cada referência repetida. |
| ConfirmReconciliation | 1 · context WriteContext da [PB-06](06-operacoes.md), 2 · allocations repeated Allocation | Exigir ao menos um vínculo, sem repetir o mesmo par no pedido. Confirmar o conjunto exato apresentado. |
| ReleaseAllocation | 1 · context WriteContext, 2 · allocation_id string UUID, 3 · expected_version int64 positivo, 4 · reason_code string | Liberar somente o vínculo escolhido, registrar autoria e motivo e preservar os demais vínculos. |
| ReconciliationReceipt | 1 · group_id string UUID, 2 · allocation_ids repeated string UUID | Retornar os identificadores afetados na ordem do pedido após a confirmação. Consultar os residuais atuais separadamente. |

- Revalidar identidade, workspace, acesso às contas e recursos, moeda, direção e [fechamento](../adr/ADR-042.md). Conciliar cada ponta de uma transferência na respectiva conta. A [importação](07-importacoes.md) preserva a evidência. Coincidência de data e valor não comprova identidade.
- Bloquear brevemente os registros envolvidos em ordem estável conforme o [ADR-044](../adr/ADR-044.md). Somar as alocações propostas por evidência e por movimento no motor financeiro. Conferir os dois lados contra os residuais atuais antes de gravar. Em conflito de versão, aplicar a [PB-02](02-conflitos.md) ao grupo inteiro. Recusar excesso com FAILED_PRECONDITION e ALLOCATION_EXCEEDS_REMAINING.
- Vincular movimentos existentes não altera saldos. Criar ou liquidar uma movimentação exige confirmação financeira própria. Desconciliar preserva o movimento e a linha original, inclusive na [reversão de lote](../features/PENDING.md). Correções seguem o [ADR-024](../adr/ADR-024.md).
- Registrar a intenção e o recibo na mesma transação. Repetições autorizadas devolvem os mesmos identificadores. Se a resposta se perder, consultar o resultado pela [PB-01](01-gravacoes.md) antes de qualquer nova intenção.

### Correspondência física aprovada

Em Financial, aplicar as [chaves compostas por workspace](../data-model/01-chaves.md) e os [decimais exatos](../data-model/06-precisao.md). Preservar a versão da evidência original e distinguir movimentos individuais das operações que os agrupam.

| Tabela | Campos e integridade |
|---|---|
| reconciliation_groups | id e workspace_id UUID obrigatórios, autor UUID, instante TIMESTAMPTZ, método e chave TEXT obrigatórios. Unicidade por workspace, autor, método e chave. Registrar a identidade do conteúdo e o recibo original para recuperação. |
| reconciliation_allocations | id, workspace_id, group_id, evidence_id e movement_id UUID obrigatórios. Valor NUMERIC positivo, moeda TEXT, posição e versão BIGINT positivas. Unicidade por grupo e posição. Indexar vínculos ativos por workspace e cada lado para conferir residuais. |
| reconciliation_releases | Uma liberação por alocação, com referência composta ao workspace e ao vínculo, autor UUID, motivo TEXT e instante TIMESTAMPTZ obrigatórios. Vincular à intenção de liberação. Preservar o vínculo anterior. Excluir as alocações com liberação registrada do cálculo dos valores alocados. |

### Verificações previstas

Uma linha externa de R$ 900 corresponde a movimentos de R$ 300 e R$ 600. Se outra sessão consumir parte dos R$ 600 antes da confirmação, rejeitar o grupo sem reservar os R$ 300. Em um cenário sem conflito, confirmar ambos e repetir a intenção sem duplicar vínculos. Liberar apenas os R$ 300 e conferir o residual dos dois lados, mantendo os R$ 600 conciliados e o saldo bancário inalterado.

Repetir a liberação com a mesma chave e verificar que o residual continua em R$ 300. Tentar liberar novamente o vínculo com outra chave e impedir uma segunda liberação. Conferir a autoria, o motivo e o vínculo de R$ 600 no histórico.
