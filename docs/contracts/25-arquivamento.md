# PB-25 — Arquivamento com pendências

**Opção B aprovada** · v1.2 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-043](../adr/ADR-043.md) preserva referências e histórico de contas, categorias e cartões arquivados. O [ADR-050](../adr/ADR-050.md) prevê arquivamento de carteiras de criptoativos. A [MD-10](../data-model/10-faturas.md) separa o cartão da conta de crédito responsável pelas faturas. Falta definir quando uma dependência impede o arquivamento.

| Opção | Critério | Consequência |
|---|---|---|
| A · Aguardar todas as pendências | Exigir a conclusão ou desvinculação de todas as operações em aberto. | Regra simples. Um cartão substituído pode continuar ativo até o fim das parcelas. |
| B · Verificar continuidade | Bloquear quando houver saldo, posição ou dependência que precise do cadastro ativo. Permitir obrigações que possam seguir integralmente por outro registro já vinculado. | Permite retirar cartões antigos de uso. Exige validar as dependências no servidor e manter as pendências visíveis. |

## Decisão aprovada · 30/12/2026

**Opção B.** Retirar o cadastro de novas operações e manter o histórico autorizado. Não transferir saldos, alterar categorias, cancelar recorrências ou quitar dívidas automaticamente.

| Cadastro | Impedimentos aprovados |
|---|---|
| [Conta](../data-model/05-contas.md) | Saldo diferente de zero, subconta ativa, transferência em trânsito ou operação futura que exija a conta. |
| [Categoria](../features/FEATURE-05.md) | Subcategoria ativa, regra, orçamento ou padrão vigente que dependa dela. Preservar classificações históricas. |
| [Cartão](../features/FEATURE-09.md) | Cobrança futura que ainda exija o instrumento. Permitir parcelas já constituídas quando continuarem consultáveis e pagáveis pela conta de crédito ativa. |
| [Carteira](../data-model/07-criptoativos.md) | Quantidade diferente de zero em qualquer ativo ou movimentação pendente, inclusive em trânsito. Conferir quantidades mesmo sem cotação. |

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Aplicar os [tipos comuns](04-compatibilidade.md).

- CheckArchive recebe 1 · workspace_id string UUID, 2 · kind enum e 3 · resource_id string UUID obrigatórios. Aceitar ACCOUNT, CATEGORY, CARD ou WALLET. Rejeitar tipo ausente ou desconhecido. Retornar 1 · version int64 positiva, 2 · allowed bool e 3 · reasons lista de códigos de bloqueio ou aviso. Exibir apenas informações autorizadas. Se a verificação for inconclusiva, impedir a confirmação.
- ArchiveAccount, ArchiveCategory, ArchiveCard e ArchiveWallet recebem 1 · context [WriteContext](06-operacoes.md), 2 · resource_id string UUID e 3 · precondition [EditPrecondition](02-conflitos.md) obrigatórios. Revalidar acesso, versão e dependências na gravação, inclusive contra criação concorrente de vínculos. Recusar impedimentos com FAILED_PRECONDITION. Preservar a autorização de leitura por recurso e impedir novos usos também por workers.
- Retornar 1 · resource_id string UUID e 2 · version int64 positiva. Em resposta perdida, recuperar o resultado pela [PB-01](01-gravacoes.md). A reativação de conta prevista na [FEATURE 02](../features/FEATURE-02.md) exige ação separada e autorizada.

### Detalhamento da reativação de conta · 30/12/2026

ReactivateAccount recebe 1 · context WriteContext, 2 · resource_id string UUID e 3 · precondition EditPrecondition. Exigir conta arquivada, autorização específica e versão vigente. Limpar archived_at e avançar a versão na mesma transação, preservando histórico, saldo e [corte de fechamento](29-fechamento.md). Retornar 1 · resource_id string UUID e 2 · version int64 positiva. Aplicar a PB-01 em caso de resposta perdida. Conferir que repetir a intenção não avança a versão novamente.

### Persistência e verificações previstas

Usar archived_at TIMESTAMPTZ anulável e version BIGINT positiva na tabela de cada recurso em Financial. Indexar por workspace e id para registros ativos. A consulta de impedimentos é transitória. Preservar referências e recibos após arquivamento.

Verificar um cartão substituído com parcelas futuras, uma carteira com ativo sem preço e uma conta com saldo negativo. Criar uma recorrência entre consulta e confirmação e conferir o bloqueio. Repetir após perda de acesso e verificar que o erro não expõe dependências privadas.
