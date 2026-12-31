# MD-10 — Cartões, parcelas e revisões de faturas

**Opção B aprovada** · v1.7 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

O [ADR-028](../adr/ADR-028.md) distingue conta de crédito, cartões, limites e faturas. Preservar o histórico ao substituir um cartão. O [ADR-027](../adr/ADR-027.md) exige registrar todas as parcelas de um plano confirmado com total e quantidade conhecidos. A [FEATURE 09](../features/FEATURE-09.md) separa simulação, antecipação confirmada e pagamento.

## Decisão estrutural

Como preservar a composição de uma fatura quando o emissor corrige uma cobrança ou a transfere para outro ciclo?

| Opção | Organização | Consequência |
|---|---|---|
| A · Estado atual e histórico de alterações | Manter a composição vigente e registrar cada alteração com os valores anteriores. | Evita repetir itens inalterados, mas exige reconstruir a composição de cada revisão para comparação. |
| B · Versões da composição | Manter uma fatura por ciclo e registrar versões imutáveis da composição recebida ou confirmada, com uma única versão vigente. | Facilita comparar revisões e explicar divergências. Exige mais armazenamento e controle de concorrência na troca de versão. |

## Decisão aprovada · 30/12/2026

**Opção B.** Manter uma fatura por conta de crédito e ciclo. A cada mudança comprovada, registrar a composição completa em uma versão imutável, preservando as anteriores. Apenas uma versão pode estar vigente. Reimportar os mesmos dados não cria outra versão. Uma alteração de estimativa ou uma simulação não substitui a versão confirmada. Pagamentos e baixas seguem a [MD-09](09-compromissos.md), ligados ao compromisso da fatura, sem duplicá-lo a cada revisão.

### Recorte físico aprovado

No schema financial, aplicar [chaves por workspace](01-chaves.md), [precisão decimal](06-precisao.md) e permissões por recurso. Entidades têm id UUID e workspace_id UUID obrigatórios. A tabela resume os campos principais.

| Tabelas | Estrutura e integridade |
|---|---|
| credit_accounts, cards | Em cards, version BIGINT e archived_at TIMESTAMPTZ opcional. Vincular cada cartão à conta de crédito. Preservar a identidade do instrumento em compras históricas. A conta de pagamento é independente. |
| credit_limits, credit_limit_accounts | Vincular contas ao limite individual ou compartilhado. Contar cada limite comum uma vez e distinguir tetos por cartão. Crédito disponível não integra recursos próprios. |
| installment_plans, installments | Vincular o plano à operação original e exigir número de parcela único por plano. Conforme a [PB-30](../contracts/30-parcelamentos.md), permitir total desconhecido em plano incompleto e vincular estado, origem e versão da evidência à estimativa. Preservar cronograma original, ajustes confirmados e identidade de cada parcela. |
| statements | Identificar a fatura pela conta de crédito e ciclo estável. Manter referência opcional ao compromisso a pagar e à versão vigente. Uma fatura projetada pode existir antes da confirmação. |
| statement_versions | Registrar statement_id UUID, revision BIGINT, recorded_at TIMESTAMPTZ, due_date DATE, currency_code TEXT, total NUMERIC e origem. Exigir revisão única por workspace e fatura. A referência vigente deve apontar para uma versão da própria fatura. |
| statement_items | Vincular cada item à versão e à origem aplicável, como compra, parcela, encargo ou crédito. Preservar valores e moedas de origem e faturamento. Para a [UX-09](../ux/09-fatura.md), indexar por workspace_id, statement_version_id UUID, source_kind TEXT e source_id UUID. Referenciar a versão do mesmo espaço. Usar o tipo e a identidade estável da origem nas duas revisões. Se a origem for ambígua, sinalizar comparação indeterminada. Não associar itens por coincidência de data e valor. |

- Na [UX-34](../ux/34-primeira-fatura.md), financial.installment_purchase_previews guarda usuário e cartão UUID, data da compra DATE, processamento DATE opcional, moeda TEXT, total NUMERIC positivo, quantidade INTEGER maior que um, ciclos e valores propostos, origem das informações, versões das dependências e expires_at TIMESTAMPTZ indexado. Em revisão, exigir plano UUID e versão BIGINT positiva juntos. Descartar prévias vencidas. Não exigir evidência de importação para uma compra manual.
- Em financial.installment_schedule_versions, registrar plan_id e installment_id UUID do mesmo plano, revision BIGINT positiva, ciclo previsto, vencimento DATE quando conhecido, moeda TEXT, valor NUMERIC positivo, origem e recorded_at TIMESTAMPTZ. Exigir unicidade por espaço, plano, revisão e parcela. Conservar cada versão completa. A referência vigente do plano aponta para uma única revisão do próprio plano. Validar quantidade, posições e soma exata na moeda contratada antes da publicação.
- Publicar a nova composição e atualizar a referência vigente atomicamente, com [controle de concorrência](../adr/ADR-044.md). Preservar a versão anterior e a evidência de origem. Se uma parcela mudar de ciclo, atualizar as duas composições vigentes na mesma transação. A parcela conserva sua identidade e só pode entrar em uma fatura vigente. O histórico permanece consultável.
- Revalidar o acesso a cada recurso. Alterações com efeito financeiro exigem confirmação. Aplicar [reversões vinculadas](../adr/ADR-024.md) e respeitar [períodos fechados](../adr/ADR-042.md). Não alterar pagamentos liquidados nem presumir a destinação de diferenças.
- Projetar somente o residual da fatura e as parcelas futuras ainda não incorporadas. Exibir créditos e saldos transportados com origem rastreável. Conciliar itens e pagamentos separadamente.

Comparar as versões imutáveis por origem e incluir o vencimento. Derivar pagamentos e saldo do compromisso vigente no motor financeiro. A consulta não cria uma nova versão nem duplica pagamentos.

A [PB-09](../contracts/09-liquidacoes.md) exige a revisão vigente da fatura e a versão do compromisso ao registrar um pagamento. Se alguma mudar, interromper a gravação e solicitar nova conferência. Preservar pagamentos anteriores e evitar repetir a despesa das compras.

A [PB-12](../contracts/12-antecipacao.md) permite usar a seleção de parcelas e o desconto simulado como rascunho. Preservar o registro manual independente. Exigir nova conferência das condições do emissor e confirmação explícita antes de alterar o cronograma.

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Permitir arquivar o cartão quando as parcelas existentes continuarem visíveis e pagáveis pela conta de crédito ativa. Bloquear se uma cobrança futura exigir o cartão.

Em financial.installment_projection_previews, vincular a seleção temporária ao usuário, workspace, conta, versão da evidência e posições propostas. Indexar o vencimento para descarte. Manter a mesma identidade ao substituir a previsão pela cobrança confirmada.

### Verificações previstas

Uma fatura confirmada de R$ 700 recebeu R$ 500. O emissor corrige uma cobrança de R$ 100 para R$ 80. Após validação e confirmação, a versão vigente totaliza R$ 680 e restam R$ 180 em aberto. Preservar a versão de R$ 700 e o único pagamento de R$ 500. Reimportar a correção não cria nova cobrança nem versão adicional.

Se o emissor transferir uma parcela de R$ 120 de abril para maio, faturas de R$ 500 e R$ 300 passam a R$ 380 e R$ 420. O total de R$ 800 permanece. Em caso de falha na atualização de um dos ciclos, preservar ambas as versões vigentes anteriores. Uma antecipação apenas simulada não altera nenhuma delas.
