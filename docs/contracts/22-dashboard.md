# PB-22 — Disponibilidade dos indicadores do dashboard

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 01](../features/FEATURE-01.md) reúne indicadores de várias origens. A [MD-17](../data-model/17-indicadores.md) permite agregar dados com cobertura válida e consultar a origem quando necessário. A decisão trata de uma falha localizada depois de validar a sessão e o acesso ao workspace.

| Opção | Resposta | Consequência |
|---|---|---|
| A · Painel completo | Aguardar todos os blocos solicitados. Se uma consulta falhar, repetir a consulta conjunta. | Simplifica o controle da resposta. Uma falha em metas pode impedir a consulta dos saldos. |
| B · Disponibilidade por bloco | Exibir blocos válidos e independentes. Identificar os indisponíveis e permitir nova consulta seletiva. | Mantém os dados úteis disponíveis. Exige conferir dependências, filtros e datas de referência para evitar totais inconsistentes. |

## Decisão aprovada · 30/12/2026

**Opção B.** Exibir os blocos válidos e independentes e permitir nova consulta seletiva dos indisponíveis. Uma indisponibilidade isolada nas metas pode preservar saldos e vencimentos. Uma falha na validação da sessão ou do workspace bloqueia todo o painel. Se uma fonte perder autorização, retirar imediatamente os indicadores e totais que dependem dela. Quando for impossível delimitar o impacto, suspender a exibição do conjunto afetado até nova validação.

### Contrato aprovado

GetDashboard é uma chamada unária de Analytics. Reutilizar os contratos públicos dos domínios conforme as [REV-03 e REV-04](../architecture/REVIEW.md). Os campos são obrigatórios salvo indicação contrária.

| Mensagem | Campos numerados | Regra |
|---|---|---|
| DashboardRequest | 1 · workspace_id string UUID, 2 · start e 3 · end CivilDate, 4 · currency string, 5 · account_ids repeated string UUID, 6 · sections repeated enum, 7 · context_id string UUID opcional | Validar escopo e filtros. Para repetir uma seção, indicar a referência original. |
| DashboardResponse | 1 · context_id string UUID, 2 · known_at Timestamp, 3 · sections repeated DashboardSection | Vincular a referência ao usuário, workspace, período, moeda, filtros e corte das fontes. |
| DashboardSection | 1 · kind enum, 2 · status enum, 3 · data mensagem tipada opcional, 4 · reason_code string opcional, 5 · as_of Timestamp | Distinguir disponível, parcial e indisponível. Omitir o conteúdo indisponível. Indicar limitações sem revelar recursos privados. |
| HealthSummary | 1 · score string decimal opcional, 2 · coverage string decimal, 3 · method_version string, 4 · period_start e 5 · period_end CivilDate, 6 · limitations repeated string | Exibir somente a nota observada elegível, sem substituir dados ausentes por zero. |

- Financial fornece os saldos e calcula os efeitos financeiros. Planning mantém [projeções e indicadores de déficit](13-projecoes.md). Reutilizar a [avaliação da carteira](10-carteira.md) no mesmo corte. Um subtotal autorizado e identificado como parcial não pode aparecer como patrimônio completo.
- Aplicar as [RN-03.01 e RN-03.02](../business-rules/03-inteligencia-artificial.md) à saúde financeira. Exigir pelo menos 80% de cobertura e as três dimensões obrigatórias. Distinguir falta de dados, nota válida igual a zero e falha de consulta.
- Revalidar o acesso ao repetir uma seção. Se não for possível reproduzir o corte, devolver FAILED_PRECONDITION com DASHBOARD_CONTEXT_EXPIRED e renovar o conjunto. Não combinar respostas de espaços, filtros ou referências diferentes. Manter valores ocultos nas [situações previstas](../adr/ADR-266.md).
- Reutilizar métricas e dependências da MD-17. A referência temporária do painel registra filtros e versões consultadas durante a validade da consulta. Não criar outra fonte de saldos nem manter transação aberta entre chamadas. Medir custo, latência e retenção conforme [L13](../architecture/GAPS.md).

### Correspondência física

Em analytics.dashboard_contexts, manter id UUID primário, workspace_id e user_id UUID, início e fim DATE, moeda TEXT, known_at e expires_at TIMESTAMPTZ obrigatórios. Garantir unicidade de (workspace_id, id) e indexar o vencimento para descarte. Vincular filtros e referências às versões consultadas, sem copiar saldos. A referência não concede acesso. Revalidar todas as dependências da seção antes de combinar o retorno com os blocos já exibidos.

### Verificações previstas

Indisponibilizar a consulta de metas e verificar que o saldo autorizado continua visível quando o usuário optar por revelar valores. Recuperar somente as metas na mesma referência. Alterar o período durante a recuperação e descartar a resposta antiga. Revogar a permissão sobre uma conta e conferir a retirada de todos os totais dependentes. Com 85% de cobertura e sem regularidade dos pagamentos, manter a nota geral indisponível.

Expirar a referência durante a repetição de uma seção. Conferir que o cliente solicita uma nova visão completa sem aproveitar totais do corte anterior. Se a sessão for revogada, ocultar também os blocos já carregados.
