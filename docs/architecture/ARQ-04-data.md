# ARQ-04 — Arquitetura de dados

**Aprovada conceitualmente** · v1.81 · 31/12/2026 · [Índice](../INDEX.md)

Aplicar com a [revisão aprovada](REVIEW.md) e os [ADRs](../adr/INDEX.md). Exemplos, candidatos e valores preliminares continuam sujeitos a validação.

1. Uma instância PostgreSQL e um banco da aplicação por ambiente.
2. Schemas separados por domínio.
3. Multitenancy por workspace.
4. Row-Level Security.
5. Padronização de tipos e identificadores.
6. Modelagem predominantemente relacional.
7. Memória de IA estruturada.
8. Registro de consumo de IA.
9. Armazenamento documental híbrido.
10. Busca híbrida com BGE-M3 e pgvector.
11. Fila persistente no PostgreSQL.
12. Transactional Outbox.
13. Agregações analíticas reconstruíveis.
14. Índices orientados às consultas.
15. Migrações controladas com Alembic.
16. Auditoria e políticas de retenção.
17. Backup e recuperação coordenados.

Adicionalmente, o usuário determinou que deverão existir
configurações administrativas especializadas por tipo documental.

## 9.1. Schemas

### identity

- users
- workspaces
- memberships
- roles
- permissions
- role_permissions
- platform_roles
- sessions

A [MD-02](../data-model/02-acesso.md) separa o acompanhamento operacional da [UX-27](../ux/27-exclusao-espacos.md) do registro mínimo de exclusões do [ADR-218](../adr/ADR-218.md). Restaurar o banco não pode reabrir um espaço excluído nem reiniciar o prazo.

A [MD-03](../data-model/03-papeis-sessoes.md) define um papel por vínculo vigente no workspace e, separadamente, no máximo um papel administrativo por usuário. A sessão identifica a pessoa. O servidor revalida as permissões atuais em cada acesso.

### financial

- accounts
- account_creation_receipts
- reserve_coverage_previews
- account_closure_history
- account_closure_previews
- transactions
- operation_previews
- proposal_confirmations
- confirmed_proposal_items
- transfers
- transfer_returns
- classification_previews
- classification_preview_items
- categories
- suppliers
- supplier_aliases
- workspace_institutions
- category_merge_previews
- supplier_merge_previews
- category_merges
- supplier_merges
- currencies
- public_quotes
- public_quote_reviews
- workspace_quotes
- reference_currency_versions
- reference_currency_previews
- manual_quote_intervals
- manual_quote_previews
- crypto_wallets
- crypto_assets
- crypto_quote_mappings
- crypto_facts
- crypto_transfer_previews
- crypto_openings
- crypto_opening_previews
- commitments
- settlements
- settlement_allocations
- settlement_components
- settlement_previews
- credit_accounts
- cards
- credit_limits
- credit_limit_accounts
- installment_plans
- installments
- installment_advance_previews
- installment_projection_previews
- installment_purchase_previews
- installment_schedule_versions
- statements
- statement_versions
- statement_items
- recurring_rules
- recurrence_rule_versions
- recurrence_previews
- recurrence_schedule_changes
- recurrence_creation_previews
- recurrence_history_links
- import_batches
- import_row_versions
- import_preview_items
- import_confirmations
- import_row_effects
- reconciliation_groups
- reconciliation_allocations
- reconciliation_releases

A [PB-08](../contracts/08-conciliacao.md) confirma em uma única transação as alocações de cada grupo revisado. Um conflito impede a gravação do grupo inteiro. Desfazer um vínculo libera apenas o valor correspondente nos dois lados e preserva o saldo bancário.

A [PB-07](../contracts/07-importacoes.md) vincula a confirmação ao lote, à versão da prévia, ao escopo e à quantidade revisada. Exigir nova revisão se a composição mudar, mesmo com quantidade idêntica. Registrar a aceitação da tarefa separadamente dos efeitos financeiros por linha. Na [UX-06](../ux/06-revisao-importacao.md), derivar os totais por motivo de import_preview_items na versão autorizada da prévia.

A [UX-37](../ux/37-cadastro-cripto.md) mantém carteiras e ativos do espaço na [MD-07](../data-model/07-criptoativos.md) e mapeamentos de preços na [MD-08](../data-model/08-cotacoes.md). Nenhum cadastro cria partidas de quantidade.

A [PB-38](../contracts/38-abertura-cripto.md) mantém uma abertura vigente por workspace, carteira e ativo em financial.crypto_openings. O descarte da prévia não elimina as referências às operações originais e às reversões.

A [UX-15](../ux/15-transferencia-cripto.md) usa financial.crypto_transfer_previews para revisar os efeitos sem criar partidas ou reservar ativos. O descarte da prévia preserva o histórico confirmado.

A [PB-11](../contracts/11-movimentacoes.md) vincula cada confirmação posterior à operação original, com versão esperada e chave de intenção própria. Preservar os efeitos já registrados e acrescentar somente o novo fato comprovado.

A [UX-36](../ux/36-cotacoes-manuais.md) separa a vigência de uso manual em financial.manual_quote_intervals da observação privada original. As prévias em financial.manual_quote_previews não participam da seleção de preços. Ver [MD-08](../data-model/08-cotacoes.md).

A [UX-45](../ux/45-moeda-referencia.md) mantém no domínio Financial a versão da referência do espaço e as prévias privadas da [MD-08](../data-model/08-cotacoes.md). A troca não altera o catálogo global.

A proposta preliminar exchange_rates foi refinada na etapa 7. A [MD-08](../data-model/08-cotacoes.md) separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações.

A [UX-35](../ux/35-criacao-recorrencias.md) separa a prévia de criação em financial.recurrence_creation_previews dos vínculos versionados em financial.recurrence_history_links. Associar operações anteriores sem criar lançamentos nem gerar ocorrências em aberto antes da primeira previsão.

A [PB-27](../contracts/27-recorrencias.md) vincula as versões de valor fixo à série em recurring_rules pelo workspace e identificador. Buscar o próximo início vigente pela posição lógica, mesmo fora da janela de geração. O descarte da prévia preserva as versões confirmadas. Na [UX-10](../ux/10-recorrencias.md), consultar as pausas e o encerramento em financial.recurrence_schedule_changes pela posição original da série.

A [PB-31](../contracts/31-cotacoes.md) mantém as decisões sobre variações atípicas em financial.public_quote_reviews. Registrar versões da política e das observações, origem independente e instante da decisão. Tornar a revisão pública elegível uma única vez na mesma transação da aprovação.

A [PB-33](../contracts/33-reservas.md) mantém em financial.reserve_coverage_previews o escopo autorizado, o corte do saldo livre e as versões consultadas. Vincular as duas alterações virtuais à mesma operação e preservar o histórico após o descarte da prévia.

A [PB-35](../contracts/35-propostas.md) separa a prévia temporária do recibo em financial.proposal_confirmations. Em financial.confirmed_proposal_items, vincular cada versão selecionada à operação correspondente e impedir reutilização. Gravar o grupo, efeitos e eventos em uma transação.

Na [UX-33](../ux/33-devolucoes.md), financial.transfer_returns vincula cada crédito de devolução à transferência e ao lançamento único da [MD-04](../data-model/04-lancamentos.md). Derivar o residual dos efeitos confirmados.

A [PB-28](../contracts/28-transferencias.md) vincula os lançamentos da transferência a financial.transfers. Derivar a pendência do residual da evidência de crédito. Preservar a linha original e evitar a duplicação de valores na importação da outra ponta.

A [PB-29](../contracts/29-fechamento.md) mantém o corte vigente em financial.accounts.closed_through. Registrar cada mudança no histórico da conta na mesma transação. O descarte das prévias não afeta o histórico.

Na [UX-38](../ux/38-cadastros.md), separar financial.workspace_institutions do catálogo global. Restringir financial.supplier_aliases ao fornecedor do mesmo espaço. A gravação cadastral não depende da confirmação de conta ou lançamento.

Na [V0.1](../roadmap/V01.md), vincular a instituição global ou privada à conta conforme a [MD-05](../data-model/05-contas.md). Registrar o recibo de criação independentemente do saldo de abertura.

A [PB-23](../contracts/23-cadastros.md) exige versão por cadastro e atualização atômica dos campos selecionados. Em financial.suppliers, restringir a categoria padrão opcional ao mesmo workspace. Remover o vínculo preserva as classificações históricas.

A [PB-26](../contracts/26-classificacao.md) mantém a seleção apta em prévias temporárias por usuário e workspace. O histórico da classificação e o recibo do lote sobrevivem ao descarte da prévia.

A [PB-25](../contracts/25-arquivamento.md) mantém archived_at TIMESTAMPTZ opcional e version BIGINT positiva em accounts, categories, cards e crypto_wallets. Indexar (workspace_id, id) para registros ativos. Preservar os vínculos históricos.

A [PB-24](../contracts/24-mesclagem.md) separa as prévias temporárias dos vínculos definitivos de mesclagem. Preservar a origem das movimentações e aplicar as permissões por recurso também nas consultas consolidadas.

A [PB-09](../contracts/09-liquidacoes.md) mantém prévias temporárias em financial.settlement_previews. Preservar o recibo confirmado independentemente do descarte da prévia. Na [UX-08](../ux/08-diferenca.md), conservar o desconto por alocação em financial.settlement_components.

A [UX-34](../ux/34-primeira-fatura.md) separa a prévia temporária da compra completa das versões do cronograma confirmado na [MD-10](../data-model/10-faturas.md). Reutilizar cada parcela quando mudar apenas o ciclo.

A [PB-30](../contracts/30-parcelamentos.md) mantém prévias temporárias em financial.installment_projection_previews. Permitir total desconhecido em planos incompletos. Preservar a origem e a revisão de cada estimativa mesmo após o descarte da prévia.

A [PB-12](../contracts/12-antecipacao.md) separa a prévia temporária de antecipação em financial.installment_advance_previews da simulação de Planning e das versões efetivas das faturas.

A [MD-09](../data-model/09-compromissos.md) reúne contas a pagar e a receber em financial.commitments. Cada pagamento ou recebimento permanece em financial.settlements. As alocações em financial.settlement_allocations exigem o mesmo workspace e a mesma direção nas duas referências.

A [MD-10](../data-model/10-faturas.md) mantém uma fatura por conta de crédito e ciclo, com versões completas e imutáveis da composição. Somente uma versão pode estar vigente. As revisões preservam o compromisso e os pagamentos já registrados.

### planning

- budgets
- budget_periods
- budget_limit_rules
- budget_limit_exceptions
- budget_limit_previews
- budget_reallocation_previews
- budget_reallocations
- plans
- plan_items
- fact_allocations
- goals
- goal_reservations
- goal_projects
- projects
- project_completion_previews
- milestones
- simulations
- simulation_versions
- simulation_inputs
- simulation_sources
- simulation_input_sources
- simulation_results
- forecasts
- projection_contexts

A [PB-13](../contracts/13-projecoes.md) mantém em planning.projection_contexts a referência temporária usada para comparar cenários. Expirar a referência não remove simulações salvas.

A [UX-42](../ux/42-simulacoes-salvas.md) exige rastrear fontes por campo em planning.simulation_input_sources. Na ausência de prova de independência, não copiar a hipótese. Não inferir autorização pela existência de uma versão salva.

A [MD-11](../data-model/11-simulacoes.md) preserva hipóteses, fontes, datas, métodos e resultados de cada versão salva. Reabrir exige revalidar o acesso às fontes. Recalcular somente a pedido e salvar a atualização em nova versão, sem alterar os fatos observados.

A [PB-32](../contracts/32-rateios.md) registra em planning.fact_allocations a versão do fato, a revisão do rateio e o estado de cada vínculo. Preservar revisões anteriores e restringir a uma atribuição vigente por espaço, plano, item e fato. A sugestão é transitória.

Na [UX-12](../ux/12-orcamento.md), Planning separa prévias temporárias de remanejamentos confirmados por período. Consultar a [PB-32](../contracts/32-rateios.md).

Na [UX-43](../ux/43-encerramento-projetos.md), planning.project_completion_previews guarda a revisão temporária do titular. A conclusão fica em planning.projects. Derivar pendências atuais pelos contratos públicos, sem gravar uma cópia de saldos.

A [UX-44](../ux/44-orcamentos-recorrentes.md) mantém regras por vigência e exceções por período em Planning. Conservar revisões anteriores e vincular cada prévia ao autor e à versão revisada.

A [MD-12](../data-model/12-planejamento.md) mantém orçamentos e projetos independentes e usa uma estrutura comum para planos, itens e atribuições por valor. Cada fato entra uma vez no consolidado autorizado. O vínculo opcional da meta com um projeto preserva as permissões e não duplica reservas.

### intelligence

A [PB-16](../contracts/16-respostas.md) registra em interactions a intenção, a etapa ativa e a última sequência. O progresso não exige persistir fragmentos brutos do provedor.

- user_profiles
- setup_drafts
- memories
- memory_deletion_previews
- memory_discard_cutoffs
- memory_sources
- personalization_controls
- learning_suspensions
- learning_exclusions
- learning_exclusion_previews
- suggestion_blocks
- interactions
- recommendations
- feedback
- feedback_shares
- prompt_versions
- llm_usage
- quota_periods
- usage_reservations
- usage_adjustments

A [UX-18](../ux/18-personalizacao.md) separa o estado atual de cada controle dos períodos de suspensão usados pela [MD-15](../data-model/15-memorias.md).

A [PB-36](../contracts/36-aprendizado.md) separa as prévias temporárias da escolha persistente por workspace, usuário e compra. Excluir um lote altera as mesmas escolhas individuais disponíveis em Minhas Memórias.

Para a [PB-17](../contracts/17-configuracao.md), manter em intelligence.setup_drafts um rascunho privado ativo por (workspace_id UUID, user_id UUID, step_id text), com version bigint positiva, saved_at timestamptz e draft jsonb validado por etapa. Na [UX-04](../ux/04-objetivos.md), guardar apenas identificadores de objetivos. Revalidar titular e acesso ao espaço na leitura e na escrita.

Na [UX-40](../ux/40-memorias.md), intelligence.memory_deletion_previews guarda a seleção temporária. intelligence.memory_discard_cutoffs impede reaprendizado a partir do histórico anterior. Os bloqueios opcionais permanecem independentes.

A [MD-15](../data-model/15-memorias.md) registra os vínculos entre cada versão da memória e suas fontes em intelligence.memory_sources. Revalidar a autorização antes de usar ou explicar o padrão. A perda de acesso bloqueia imediatamente o uso das inferências dependentes, mesmo antes da reavaliação em segundo plano.

A [UX-24](../ux/24-privacidade-feedback.md) exige ao menos 20 pessoas distintas com votos vigentes por grupo e período fechado, inclusive por motivo divulgado. Mesmo atingido o mínimo, omitir resultados identificáveis por concentração ou comparação com divulgações anteriores. Contar cada usuário uma vez no grupo, mesmo entre espaços diferentes. Reavaliar após alterações e retiradas. Manter a contagem de pessoas interna ao servidor.

A [PB-21](../contracts/21-feedback.md) separa o voto vigente da cópia do trecho compartilhado com autorização explícita. A revogação do compartilhamento preserva o voto.

### documents

A [PB-14](../contracts/14-envios.md) mantém no PostgreSQL a posição confirmada e as referências aos blocos temporários. Os bytes ficam fora do banco. Coordenar o descarte dos envios abandonados com a conclusão de versões.

- uploads
- upload_blocks
- documents
- document_versions
- collections
- tags
- chunks
- embeddings
- document_links
- document_types
- processing_profiles
- processing_profile_versions
- retrieval_profiles
- metadata_schemas
- metadata_extractions
- field_reviews
- processing_runs
- index_generations
- generation_items

A [PB-34](../contracts/34-revisao-documental.md) agrupa as decisões de field_reviews por review_id. Preservar a revisão por campo e gravar o grupo atomicamente após conferir a origem e as versões selecionadas.

A [MD-13](../data-model/13-metadados.md) mantém identidade, permissões, versões e origem em colunas relacionais. Os campos variáveis em JSONB seguem o esquema versionado do perfil documental. Preservar as leituras automáticas e as revisões humanas separadamente.

A [MD-14](../data-model/14-geracoes.md) permite que gerações da mesma versão documental referenciem trechos e vetores imutáveis com compatibilidade comprovada. Restringir o reaproveitamento ao mesmo workspace e cadastro. Preservar a origem e verificar referências e retenção antes do descarte.

### analytics

- dashboard_contexts
- dashboard_preferences
- dashboard_layout_items
- dashboard_seen_indicators
- metrics
- behavioral_patterns
- financial_health
- insights
- aggregations
- aggregation_dependencies
- retrieval_evaluations

### automation

- jobs
- job_attempts
- scheduled_tasks
- outbox_events
- event_deliveries
- notifications
- financial_alert_reads
- document_reminders
- reminder_reviews
- financial_alert_preferences
- unusual_spend_rules
- unusual_spend_alerts

Na [UX-39](../ux/39-lembretes-documentais.md), automation.document_reminders preserva a data confirmada. automation.reminder_reviews guarda referências versionadas ao conflito da [PB-34](../contracts/34-revisao-documental.md), sem duplicar trechos. A [PB-37](../contracts/37-alertas.md) detalha a entrega e a revisão.

A [UX-26](../ux/26-consultas-cotacoes.md) vincula a política de fontes da [MD-20](../data-model/20-configuracoes.md) ao controle de consumo de Automation na [MD-18](../data-model/18-filas.md). Manter a identidade da cota entre versões e compartilhar o saldo entre rotinas do mesmo contrato.

Na [UX-21](../ux/21-alertas.md), automation.financial_alert_preferences guarda a configuração pessoal do espaço. A preferência por avisos nativos permanece local por usuário e dispositivo.

A [UX-41](../ux/41-gastos-incomuns.md) separa regras pessoais em automation.unusual_spend_rules e ocorrências por compra em automation.unusual_spend_alerts. A [PB-37](../contracts/37-alertas.md) mantém a referência à avaliação, sem copiar o histórico de compras para notificações.

Na [UX-32](../ux/32-alertas-planejamento.md), guardar três preferências preventivas independentes em automation.financial_alert_preferences. Manter a ocorrência e sua revisão em automation.planning_alert_occurrences conforme a [PB-37](../contracts/37-alertas.md). Preservar a separação entre previsões e fatos.

Na [UX-31](../ux/31-alertas-cripto.md), automation.crypto_price_rules guarda a condição e a última avaliação válida por regra. automation.crypto_price_occurrences identifica cada entrada na condição. A leitura e a entrega não alteram o estado da comparação.

A [PB-37](../contracts/37-alertas.md) mantém em automation.financial_alert_reads a maior revisão lida por workspace, destinatário e alerta. Atualizar read_at somente quando a revisão lida avançar.

A [PB-19](../contracts/19-reconexao.md) mantém a revisão visível da tarefa e ordena notificações por destinatário e escopo. A posição de recuperação é independente do estado de leitura.

A [MD-18](../data-model/18-filas.md) consolidou as filas lógicas em `automation.jobs` e separou as tentativas em `automation.job_attempts` e as entregas por evento e consumidor em `automation.event_deliveries`.

### administration

- settings
- setting_versions
- setting_activations
- activation_previews
- ai_providers
- ai_models
- routing_rules
- quotas
- feature_flags
- audit_events
- requests
- support_tickets
- suggestions
- request_messages
- request_reads
- support_notes

Na [UX-19](../ux/19-suporte.md), derivar a lista “Minha ação” das situações de administration.support_tickets, sem gravar atribuições ou duplicar chamados.

A [PB-20](../contracts/20-solicitacoes.md) compartilha protocolo, autoria, tipo e datas na lista pessoal. Manter detalhes, permissões e filas administrativas separados por canal. O feedback da IA permanece fora dos dois canais.

A [PB-39](../contracts/39-ativacao.md) agrupa vigências relacionadas em administration.setting_activations pelo mesmo activation_set_id UUID indexado. Descartar prévias vencidas de administration.activation_previews sem perder a trilha da decisão.

A [MD-20](../data-model/20-configuracoes.md) compartilha o histórico de versões e ativações em Administration. Rotas e cotas mantêm campos próprios. Vincular cada tentativa às versões aplicadas e preservar o consumo e as reservas ao trocar a política.

A [UX-29](../ux/29-auditoria.md) define 90 dias para tentativas negadas e falhas de autorização, 180 dias para acessos sensíveis e exportações autorizados e 365 dias para alterações de permissões, configurações críticas, exclusões e restaurações efetivadas. Contar desde o evento, sem renovar na consulta, correção ou restauração.

A [MD-19](../data-model/19-auditoria.md) centraliza a auditoria em `administration.audit_events`. Restringir consultas por finalidade, escopo e recurso. Aplicar retenção por registro sem copiar conteúdo privado ou credenciais.

Essas entidades são conceituais e preliminares.

A [etapa 7](../data-model/INDEX.md) detalha a modelagem física. As propostas aguardam validação antes de se tornarem definitivas.
Não criar tabelas desnecessárias apenas porque foram citadas.

A propriedade definitiva de entidades transversais, como
prompts e perfis especializados, deverá ser consolidada
sem duplicação entre schemas.

## 9.2. Multitenancy

O workspace será a unidade principal de isolamento.

**Escopos**

- Global.
- Usuário.
- Workspace.
- Operacional.

Tabelas pertencentes aos workspaces deverão possuir
workspace_id obrigatório.

Reforçar integridade referencial entre entidades do mesmo
workspace, inclusive por chaves compostas quando necessário.

A [MD-01](../data-model/01-chaves.md) definiu chave primária UUID individual para entidades com identidade própria no workspace. Incluir workspace_id nas chaves estrangeiras entre entidades do mesmo espaço e garantir UNIQUE (workspace_id, id) nas tabelas referenciadas pelo par.

Não criar um banco ou schema por cliente.

**Utilizar dupla proteção**

1. Backend valida usuário, contexto e permissões.
2. PostgreSQL utiliza Row-Level Security.

**O usuário de runtime do banco**

- Não será proprietário das tabelas.
- Não possuirá BYPASSRLS.
- Não deverá ser superusuário.

O contexto deverá ser estabelecido dentro da transação,
sem contaminar conexões reutilizadas pelo pool.

RLS deverá contemplar leitura e escrita.

Negar acessos na ausência de contexto válido.

Workers e tarefas assíncronas também deverão estabelecer
seu contexto de segurança.

## 9.3. Padronização de dados

- UUID para identificadores.
- NUMERIC para dinheiro.
- NUMERIC com precisão ampliada para câmbio.
- DATE para datas civis financeiras.
- TIMESTAMPTZ para eventos e instantes.
- BOOLEAN para indicadores.
- TEXT para textos.
- JSONB quando justificado.
- vector(1024) para BGE-M3.
- BIGINT para controle de versão quando aplicável.

A [MD-06](../data-model/06-precisao.md) adota NUMERIC sem escala fixa na coluna. Financial e PostgreSQL validam finitude, magnitude e escala conforme a política versionada da unidade e da finalidade. Rejeitar frações incompatíveis sem arredondamento implícito.

**Campos de controle, conforme necessidade**

- id.
- workspace_id.
- created_at.
- created_by.
- updated_at.
- updated_by.
- version.
- archived_at.

Utilizar modelagem predominantemente relacional.

**JSONB poderá ser utilizado para**

- Parâmetros específicos de modelos.
- Metadados variáveis.
- Payloads versionados.
- Respostas estruturadas da IA.
- Preferências flexíveis.

Não utilizar JSONB indiscriminadamente em substituição à
modelagem relacional.

## 9.4. Memória de IA

A memória será estruturada e evolutiva.

**Categorias**

- Perfil.
- Preferências.
- Contexto financeiro.
- Metas.
- Restrições.
- Comportamento.
- Regras aprendidas.
- Feedback.
- Correções.
- Recomendações aceitas e rejeitadas.

**Cada memória poderá possuir**

- Tipo.
- Conteúdo.
- Origem.
- Confiança.
- Data de identificação.
- Última validação.
- Escopo.
- Estado.
- Validade temporal.
- Versão.

**Estados possíveis**

- Inferida.
- Confirmada.
- Corrigida.
- Descartada.

Preferências pessoais pertencem ao usuário.

Memórias derivadas de dados financeiros pertencem ao
contexto autorizado do workspace.

O assistente deverá selecionar apenas as informações
necessárias para cada tarefa.

Não enviar todo o histórico financeiro ao LLM.
Não manter memória baseada exclusivamente em conversas.
Não utilizar RAG como substituto de SQL para operações
financeiras estruturadas.

## 9.5. Governança do consumo de IA

A [UX-30](../ux/30-cotas-ia.md) limita as chamadas automáticas opcionais dentro de cada cota compartilhada de IA. Sem teto automático definido, suspendê-las nessa cota. Pedidos diretos podem usar o saldo geral disponível, respeitando todos os demais limites. O teto adicional não amplia o orçamento.

A [MD-16](../data-model/16-consumo-ia.md) mantém o consumo apurado e as reservas pendentes por cota e período UTC na mesma transação dos registros da tentativa. O histórico permite reconstruir os totais. Contar cada tentativa uma única vez nos relatórios de gasto, mesmo quando ela afeta várias cotas.

**Registrar**

- Provedor.
- Modelo.
- Usuário.
- Workspace.
- Funcionalidade.
- Tokens de entrada.
- Tokens de saída.
- Tokens de cache quando disponíveis.
- Tokens de raciocínio quando disponibilizados.
- Custo estimado.
- Latência.
- Versão do prompt.
- Status.
- Erros.
- Identificador de execução.

Evitar logs indiscriminados de conteúdos financeiros sensíveis.

## 9.6. Armazenamento documental

O [ADR-131](../adr/ADR-131.md) permite que versões lógicas de cadastros independentes apontem para o mesmo original imutável no S3 dentro de um workspace, mediante identidade binária e políticas compatíveis. Preservar os derivados por cadastro e verificar referências e retenção antes de excluir o objeto.

**Amazon S3**

- Arquivos originais.
- Versões.
- Miniaturas.
- Artefatos derivados.
- Arquivos processados.

**PostgreSQL**

- Metadados.
- Permissões.
- Conteúdo textual extraído.
- Chunks.
- Embeddings.
- Relacionamentos.
- Histórico de processamento.
- Configurações documentais.

**Organização lógica**

```text
Document
 └── DocumentVersion
      └── ProcessingRun
           └── DocumentChunk
                └── Embedding
```

**Cada embedding deverá preservar**

- workspace_id.
- chunk_id.
- model_id.
- model_revision.
- embedding.
- content_hash.
- created_at.
- Referência à configuração utilizada.
- Identificação da geração do índice.

O documento deverá preservar a localização de origem dos
trechos, como página, seção ou outra referência adequada.

## 9.7. Busca documental

**Utilizar busca híbrida**

- PostgreSQL Full Text Search.
- pgvector.
- Metadados estruturados.
- Filtros de autorização.
- Combinação e ordenação de resultados.
- Reranking quando justificado.

Iniciar com busca vetorial exata para conjuntos pequenos.
Avaliar HNSW mediante benchmarks e crescimento.

Não misturar vetores incompatíveis de modelos diferentes.

A versão do pgvector deverá ser compatível entre DEV e RDS.

## 9.8. Fila PostgreSQL

**Estados**

- PENDING
- RUNNING
- RETRY_WAIT
- COMPLETED
- CANCELLED
- FAILED

**Requisitos**

- Prioridade.
- Agendamento.
- Tentativas máximas.
- Backoff.
- Progresso.
- Identificação do worker.
- Lease com validade.
- Recuperação de tarefas interrompidas.
- Idempotência.
- Cancelamento.
- Histórico.

Utilizar FOR UPDATE SKIP LOCKED para reserva concorrente de
tarefas quando aplicável.

Realizar reserva em transações curtas.

Não manter bloqueios do banco durante inferências, OCR ou
operações demoradas.

## 9.9. Transactional Outbox

Persistir operação de negócio e evento relevante na mesma
transação PostgreSQL.

Um dispatcher deverá processar os eventos posteriormente.

Consumidores deverão ser idempotentes, pois poderá existir
reentrega.

Não assumir garantia automática de exactly-once.

## 9.10. Dados analíticos

**Utilizar**

- Consultas diretas.
- Views.
- Agregações persistidas quando necessário.

Indicadores derivados deverão ser reconstruíveis.

Registrar data de atualização e versão das fórmulas quando
aplicável.

Agregações não substituem a fonte oficial das movimentações.

A [PB-22](../contracts/22-dashboard.md) permite exibir blocos independentes e repetir a consulta de uma seção no mesmo corte. Bloquear o painel se a sessão ou o acesso ao workspace não puderem ser validados. Remover resultados e totais dependentes de uma fonte revogada. A referência temporária em analytics.dashboard_contexts não duplica saldos.

Na [UX-22](../ux/22-saude-financeira.md), abrir os detalhes pela composição das seis dimensões, com período, método, notas, pesos, contribuições e lacunas. Manter acesso aos critérios e à evolução em tabela acessível, separando períodos não comparáveis. A apresentação independe da IA.

A [MD-17](../data-model/17-indicadores.md) prevê resumos diários reconstruíveis de receitas e despesas por recurso, moeda, categoria e regime. Revalidar o acesso antes de exibir cada resultado. Se o resumo incluir dados sem autorização, consultar apenas os fatos autorizados na origem.

## 9.11. Desempenho

**Índices**

- B-tree.
- Unique.
- GIN.
- Índices parciais.
- HNSW quando justificado.

Considerar índices compostos por workspace_id e filtros
frequentes.

**Monitorar**

- Consultas lentas.
- Planos de execução.
- Utilização de índices.
- Pool de conexões.
- CPU e memória.
- Crescimento das tabelas.
- Autovacuum.
- Concorrência dos workers.

Não utilizar particionamento generalizado inicialmente.

## 9.12. Migrações, auditoria e backup

- Alembic como mecanismo oficial.
- Migrações versionadas e revisadas.
- CI com testes de migração.
- Evitar alterações manuais em produção.
- Separar histórico financeiro, auditoria e logs operacionais.
- Retenção específica por tipo de dado.
- Exclusão coordenada de dados derivados.
- Backup automatizado do RDS.
- Recuperação pontual conforme política definida.
- Versionamento dos objetos S3.
- Procedimentos de restauração testados.
- Verificação de consistência entre S3 e PostgreSQL.
- Capacidade de reconstruir embeddings.
- Capacidade de reconstruir indicadores.

A [UX-28](../ux/28-recuperacao.md) estabelece uma janela móvel de 30 dias para recuperação coordenada do banco e dos documentos. A expiração depende da verificação das cópias e restaurações em curso. Reaplicar exclusões e restrições antes de liberar acessos ou automações.

Acompanhar a cobertura efetiva por intervalo. Um ponto só é consistente quando as versões de objetos necessárias estão disponíveis. Uma versão criada antes da janela pode continuar necessária dentro dela. Se faltar uma versão, marcar a lacuna, sem substituição pelo arquivo atual. Inventariar também snapshots manuais e restaurações em andamento. Verificar o descarte e conservar o [registro mínimo](../adr/ADR-218.md) enquanto faltar evidência de que as dependências terminaram.

A [ARQ-12.01](../adr/ADR-386.md) definiu RPO de 15 minutos para dados financeiros confirmados e RTO de 4 horas para o serviço financeiro essencial. Validar ambas as metas em ensaio de recuperação antes da produção.
