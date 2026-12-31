# Matriz de rastreabilidade

[Catálogo](INDEX.md) · 31/12/2026 · v0.1

As 589 referências incluem diretrizes, decisões históricas e lacunas abertas. Q01 a Q17 são atalhos locais para as perguntas numeradas do refinamento. O ID do requisito e o do cenário só valem dentro da SPEC indicada. Os vínculos medem cobertura documental. Não medem aprovação, implementação ou execução.

## Precedência

- [ADR-345](../adr/ADR-345.md) substitui 336 a 338 e 342 e ajusta 339 a 341, 343 e 344. A [SPEC-836](administration/SPEC-836.md) mantém só atendimento direto pelo administrador geral.
- [ADR-192](../adr/ADR-192.md) adia o MFA integralmente. [ADR-354](../adr/ADR-354.md) adia a escolha móvel. [FEATUREs 10, 11 e 25](deferred/INDEX.md) permanecem futuras.
- [ADR-087](../adr/ADR-087.md) revê a vedação de coleta automática do ADR-054. O preço manual aplicável tem prioridade.
- [UX-31](../ux/31-alertas-cripto.md) e [bloco 4](../business-rules/04-documentos-automacoes.md) incluem a igualdade no alerta de preço. O exemplo estrito da pergunta 16 é histórico.
- [REV-09 e REV-11](../architecture/REVIEW.md) exigem benchmark antes de dimensionar embeddings e remetem à sequência atual do roadmap.

## Funcionalidades · 32

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [FEATURE-01](../features/FEATURE-01.md) | DASHBOARD FINANCEIRO | [SPEC-101](analytics/SPEC-101.md) | FR-001 | CT-001 |
| [FEATURE-02](../features/FEATURE-02.md) | CONTAS FINANCEIRAS | [SPEC-102](financial/SPEC-102.md) | FR-001 | CT-001 |
| [FEATURE-03](../features/FEATURE-03.md) | RECEITAS E DESPESAS | [SPEC-103](financial/SPEC-103.md) | FR-001 | CT-001 |
| [FEATURE-04](../features/FEATURE-04.md) | TRANSFERÊNCIAS | [SPEC-104](financial/SPEC-104.md) | FR-001 | CT-001 |
| [FEATURE-05](../features/FEATURE-05.md) | CATEGORIAS E SUBCATEGORIAS | [SPEC-105](financial/SPEC-105.md) | FR-001 | CT-001 |
| [FEATURE-06](../features/FEATURE-06.md) | FORNECEDORES | [SPEC-106](financial/SPEC-106.md) | FR-001 | CT-001 |
| [FEATURE-07](../features/FEATURE-07.md) | RECORRÊNCIAS | [SPEC-107](financial/SPEC-107.md) | FR-001 | CT-001 |
| [FEATURE-08](../features/FEATURE-08.md) | CONTAS A PAGAR E RECEBER | [SPEC-108](financial/SPEC-108.md) | FR-001 | CT-001 |
| [FEATURE-09](../features/FEATURE-09.md) | CARTÕES DE CRÉDITO | [SPEC-109](financial/SPEC-109.md) | FR-001 | CT-001 |
| [FEATURE-10](../features/FEATURE-10.md) | DÍVIDAS E FINANCIAMENTOS | [SPEC-110](deferred/SPEC-110.md) | FR-001 | CT-001 |
| [FEATURE-11](../features/FEATURE-11.md) | INVESTIMENTOS | [SPEC-111](deferred/SPEC-111.md) | FR-001 | CT-001 |
| [FEATURE-12](../features/FEATURE-12.md) | ORÇAMENTO FINANCEIRO | [SPEC-112](planning/SPEC-112.md) | FR-001 | CT-001 |
| [FEATURE-13](../features/FEATURE-13.md) | FLUXO DE CAIXA E PROJEÇÕES | [SPEC-113](planning/SPEC-113.md) | FR-001 | CT-001 |
| [FEATURE-14](../features/FEATURE-14.md) | METAS FINANCEIRAS | [SPEC-114](planning/SPEC-114.md) | FR-001 | CT-001 |
| [FEATURE-15](../features/FEATURE-15.md) | PLANEJAMENTO POR PROJETOS | [SPEC-115](planning/SPEC-115.md) | FR-001 | CT-001 |
| [FEATURE-16](../features/FEATURE-16.md) | SIMULADOR DE DECISÕES | [SPEC-116](planning/SPEC-116.md) | FR-001 | CT-001 |
| [FEATURE-17](../features/FEATURE-17.md) | IMPORTAÇÃO FINANCEIRA | [SPEC-117](financial/SPEC-117.md) | FR-001 | CT-001 |
| [FEATURE-18](../features/FEATURE-18.md) | CONCILIAÇÃO | [SPEC-118](financial/SPEC-118.md) | FR-001 | CT-001 |
| [FEATURE-19](../features/FEATURE-19.md) | LEITURA INTELIGENTE DE COMPROVANTES | [SPEC-119](document/SPEC-119.md) | FR-001 | CT-001 |
| [FEATURE-20](../features/FEATURE-20.md) | LANÇAMENTOS EM LINGUAGEM NATURAL | [SPEC-120](intelligence/SPEC-120.md) | FR-001 | CT-001 |
| [FEATURE-21](../features/FEATURE-21.md) | CLASSIFICAÇÃO INTELIGENTE | [SPEC-121](intelligence/SPEC-121.md) | FR-001 | CT-001 |
| [FEATURE-22](../features/FEATURE-22.md) | ASSISTENTE FINANCEIRO PESSOAL | [SPEC-122](intelligence/SPEC-122.md) | FR-001 | CT-001 |
| [FEATURE-23](../features/FEATURE-23.md) | ANÁLISE COMPORTAMENTAL | [SPEC-123](analytics/SPEC-123.md) | FR-001 | CT-001 |
| [FEATURE-24](../features/FEATURE-24.md) | ALERTAS PROATIVOS | [SPEC-124](automation/SPEC-124.md) | FR-001 | CT-001 |
| [FEATURE-25](../features/FEATURE-25.md) | RELATÓRIOS INTELIGENTES AVANÇADOS | [SPEC-125](deferred/SPEC-125.md) | FR-001 | CT-001 |
| [FEATURE-26](../features/FEATURE-26.md) | PERSONALIZAÇÃO E APRENDIZADO CONTÍNUO | [SPEC-126](intelligence/SPEC-126.md) | FR-001 | CT-001 |
| [FEATURE-27](../features/FEATURE-27.md) | INDICADOR DE SAÚDE FINANCEIRA | [SPEC-127](analytics/SPEC-127.md) | FR-001 | CT-001 |
| [FEATURE-28](../features/FEATURE-28.md) | GESTÃO DOCUMENTAL INTELIGENTE COM RAG | [SPEC-128](document/SPEC-128.md) | FR-001 | CT-001 |
| [FEATURE-29](../features/FEATURE-29.md) | GESTÃO MULTIMOEDAS | [SPEC-129](financial/SPEC-129.md) | FR-001 | CT-001 |
| [FEATURE-30](../features/FEATURE-30.md) | USUÁRIOS E ESPAÇOS FINANCEIROS | [SPEC-130](identity/SPEC-130.md) | FR-001 | CT-001 |
| [FEATURE-31](../features/FEATURE-31.md) | ADMINISTRAÇÃO DA PLATAFORMA | [SPEC-131](administration/SPEC-131.md) | FR-001 | CT-001 |
| [FEATURE-32](../features/FEATURE-32.md) | CARTEIRA DE CRIPTOATIVOS | [SPEC-132](financial/SPEC-132.md) | FR-001 | CT-001 |

## Refinamento funcional · 17

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [Q01](../features/PENDING.md) | FEATURE-02 · CONTAS FINANCEIRAS | [SPEC-102](financial/SPEC-102.md) | FR-002 | CT-002 |
| [Q02](../features/PENDING.md) | FEATURE-02 · CONTAS FINANCEIRAS | [SPEC-102](financial/SPEC-102.md) | FR-003 | CT-003 |
| [Q03](../features/PENDING.md) | FEATURE-29 · GESTÃO MULTIMOEDAS | [SPEC-129](financial/SPEC-129.md) | FR-002 | CT-002 |
| [Q04](../features/PENDING.md) | FEATURE-02 · CONTAS FINANCEIRAS | [SPEC-102](financial/SPEC-102.md) | FR-004 | CT-004 |
| [Q05](../features/PENDING.md) | FEATURE-03 · RECEITAS E DESPESAS | [SPEC-103](financial/SPEC-103.md) | FR-002 | CT-002 |
| [Q06](../features/PENDING.md) | FEATURE-06 · FORNECEDORES | [SPEC-106](financial/SPEC-106.md) | FR-002 | CT-002 |
| [Q07](../features/PENDING.md) | FEATURE-07 · RECORRÊNCIAS | [SPEC-107](financial/SPEC-107.md) | FR-002 | CT-002 |
| [Q08](../features/PENDING.md) | FEATURE-09 · CARTÕES DE CRÉDITO | [SPEC-109](financial/SPEC-109.md) | FR-002 | CT-002 |
| [Q09](../features/PENDING.md) | FEATURE-12 · ORÇAMENTO FINANCEIRO | [SPEC-112](planning/SPEC-112.md) | FR-002 | CT-002 |
| [Q10](../features/PENDING.md) | FEATURE-14 · METAS FINANCEIRAS | [SPEC-114](planning/SPEC-114.md) | FR-002 | CT-002 |
| [Q11](../features/PENDING.md) | FEATURE-17 · IMPORTAÇÃO FINANCEIRA | [SPEC-117](financial/SPEC-117.md) | FR-002 | CT-002 |
| [Q12](../features/PENDING.md) | FEATURE-19 · LEITURA INTELIGENTE DE COMPROVANTES | [SPEC-119](document/SPEC-119.md) | FR-002 | CT-002 |
| [Q13](../features/PENDING.md) | FEATURE-20 · LANÇAMENTOS EM LINGUAGEM NATURAL | [SPEC-120](intelligence/SPEC-120.md) | FR-002 | CT-002 |
| [Q14](../features/PENDING.md) | FEATURE-27 · INDICADOR DE SAÚDE FINANCEIRA | [SPEC-127](analytics/SPEC-127.md) | FR-002 | CT-002 |
| [Q15](../features/PENDING.md) | FEATURE-23 · ANÁLISE COMPORTAMENTAL | [SPEC-123](analytics/SPEC-123.md) | FR-002 | CT-002 |
| [Q16](../features/PENDING.md) | FEATURE-24 · ALERTAS PROATIVOS | [SPEC-124](automation/SPEC-124.md) | FR-002 | CT-002 |
| [Q17](../features/PENDING.md) | FEATURE-24 · ALERTAS PROATIVOS | [SPEC-124](automation/SPEC-124.md) | FR-003 | CT-003 |

## Regras de negócio · 9

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [RN-01.01](../business-rules/01-nucleo-financeiro.md) | Calendário de recorrências | [SPEC-051](rules/SPEC-051.md) | FR-001 | CT-001 |
| [RN-01.02](../business-rules/01-nucleo-financeiro.md) | Custo médio de moeda estrangeira entre contas próprias | [SPEC-051](rules/SPEC-051.md) | FR-002 | CT-002 |
| [RN-01.03](../business-rules/01-nucleo-financeiro.md) | Defasagem de cotações na avaliação patrimonial | [SPEC-051](rules/SPEC-051.md) | FR-003 | CT-003 |
| [RN-02.01](../business-rules/02-planejamento.md) | Compromissos vencidos no fluxo projetado | [SPEC-052](rules/SPEC-052.md) | FR-001 | CT-001 |
| [RN-02.02](../business-rules/02-planejamento.md) | Cenários para despesas variáveis | [SPEC-052](rules/SPEC-052.md) | FR-002 | CT-002 |
| [RN-03.01](../business-rules/03-inteligencia-artificial.md) | Índice de saúde financeira | [SPEC-053](rules/SPEC-053.md) | FR-001 | CT-001 |
| [RN-03.02](../business-rules/03-inteligencia-artificial.md) | Cálculo das seis notas individuais | [SPEC-053](rules/SPEC-053.md) | FR-002 | CT-002 |
| [RN-04.01](../business-rules/04-documentos-automacoes.md) | Alertas de saldo projetado negativo | [SPEC-054](rules/SPEC-054.md) | FR-001 | CT-001 |
| [RN-05.01](../business-rules/05-administracao-governanca.md) | Renovação das cotas de IA | [SPEC-055](rules/SPEC-055.md) | FR-001 | CT-001 |

## Contratos · 39

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [PB-01](../contracts/01-gravacoes.md) | Consulta de gravações após perda de conexão | [SPEC-201](contracts/SPEC-201.md) | FR-001 | CT-001 |
| [PB-02](../contracts/02-conflitos.md) | Conflitos de edição e releitura | [SPEC-202](contracts/SPEC-202.md) | FR-001 | CT-001 |
| [PB-03](../contracts/03-paginacao.md) | Paginação e estabilidade das listas | [SPEC-203](contracts/SPEC-203.md) | FR-001 | CT-001 |
| [PB-04](../contracts/04-compatibilidade.md) | Compatibilidade dos clientes e tipos comuns | [SPEC-204](contracts/SPEC-204.md) | FR-001 | CT-001 |
| [PB-05](../contracts/05-sessoes.md) | Sessões e abertura do workspace | [SPEC-205](contracts/SPEC-205.md) | FR-001 | CT-001 |
| [PB-06](../contracts/06-operacoes.md) | Operações financeiras de escrita | [SPEC-206](contracts/SPEC-206.md) | FR-001 | CT-001 |
| [PB-07](../contracts/07-importacoes.md) | Confirmação de importações por lote | [SPEC-207](contracts/SPEC-207.md) | FR-001 | CT-001 |
| [PB-08](../contracts/08-conciliacao.md) | Conciliação de múltiplos movimentos | [SPEC-208](contracts/SPEC-208.md) | FR-001 | CT-001 |
| [PB-09](../contracts/09-liquidacoes.md) | Prévia de pagamentos, recebimentos e faturas | [SPEC-209](contracts/SPEC-209.md) | FR-001 | CT-001 |
| [PB-10](../contracts/10-carteira.md) | Avaliação da carteira de criptoativos | [SPEC-210](contracts/SPEC-210.md) | FR-001 | CT-001 |
| [PB-11](../contracts/11-movimentacoes.md) | Movimentações de criptoativos em etapas | [SPEC-211](contracts/SPEC-211.md) | FR-001 | CT-001 |
| [PB-12](../contracts/12-antecipacao.md) | Antecipação de parcelas do cartão | [SPEC-212](contracts/SPEC-212.md) | FR-001 | CT-001 |
| [PB-13](../contracts/13-projecoes.md) | Fluxo de caixa e comparação de cenários | [SPEC-213](contracts/SPEC-213.md) | FR-001 | CT-001 |
| [PB-14](../contracts/14-envios.md) | Retomada do envio de documentos | [SPEC-214](contracts/SPEC-214.md) | FR-001 | CT-001 |
| [PB-15](../contracts/15-consulta-documental.md) | Busca, trechos e abertura de documentos | [SPEC-215](contracts/SPEC-215.md) | FR-001 | CT-001 |
| [PB-16](../contracts/16-respostas.md) | Entrega de respostas do assistente | [SPEC-216](contracts/SPEC-216.md) | FR-001 | CT-001 |
| [PB-17](../contracts/17-configuracao.md) | Revisão da configuração inicial | [SPEC-217](contracts/SPEC-217.md) | FR-001 | CT-001 |
| [PB-18](../contracts/18-ferramentas.md) | Ferramentas MCP do usuário e da administração | [SPEC-218](contracts/SPEC-218.md) | FR-001 | CT-001 |
| [PB-19](../contracts/19-reconexao.md) | Recuperação de tarefas e notificações | [SPEC-219](contracts/SPEC-219.md) | FR-001 | CT-001 |
| [PB-20](../contracts/20-solicitacoes.md) | Protocolos de suporte e sugestões | [SPEC-220](contracts/SPEC-220.md) | FR-001 | CT-001 |
| [PB-21](../contracts/21-feedback.md) | Indicadores e privacidade do feedback de IA | [SPEC-221](contracts/SPEC-221.md) | FR-001 | CT-001 |
| [PB-22](../contracts/22-dashboard.md) | Disponibilidade dos indicadores do dashboard | [SPEC-222](contracts/SPEC-222.md) | FR-001 | CT-001 |
| [PB-23](../contracts/23-cadastros.md) | Edição de cadastros por campo | [SPEC-223](contracts/SPEC-223.md) | FR-001 | CT-001 |
| [PB-24](../contracts/24-mesclagem.md) | Prévia de mesclagem de categorias e fornecedores | [SPEC-224](contracts/SPEC-224.md) | FR-001 | CT-001 |
| [PB-25](../contracts/25-arquivamento.md) | Arquivamento com pendências | [SPEC-225](contracts/SPEC-225.md) | FR-001 | CT-001 |
| [PB-26](../contracts/26-classificacao.md) | Classificação em lote com pendências | [SPEC-226](contracts/SPEC-226.md) | FR-001 | CT-001 |
| [PB-27](../contracts/27-recorrencias.md) | Alterações programadas em recorrências | [SPEC-227](contracts/SPEC-227.md) | FR-001 | CT-001 |
| [PB-28](../contracts/28-transferencias.md) | Crédito identificado antes da saída | [SPEC-228](contracts/SPEC-228.md) | FR-001 | CT-001 |
| [PB-29](../contracts/29-fechamento.md) | Fechamento de conta com pendências | [SPEC-229](contracts/SPEC-229.md) | FR-001 | CT-001 |
| [PB-30](../contracts/30-parcelamentos.md) | Projeção de parcelamentos importados em andamento | [SPEC-230](contracts/SPEC-230.md) | FR-001 | CT-001 |
| [PB-31](../contracts/31-cotacoes.md) | Validação de cotações públicas atípicas | [SPEC-231](contracts/SPEC-231.md) | FR-001 | CT-001 |
| [PB-32](../contracts/32-rateios.md) | Revisão de rateios em orçamentos e projetos | [SPEC-232](contracts/SPEC-232.md) | FR-001 | CT-001 |
| [PB-33](../contracts/33-reservas.md) | Cobertura insuficiente de reservas | [SPEC-233](contracts/SPEC-233.md) | FR-001 | CT-001 |
| [PB-34](../contracts/34-revisao-documental.md) | Revisão conjunta de campos documentais | [SPEC-234](contracts/SPEC-234.md) | FR-001 | CT-001 |
| [PB-35](../contracts/35-propostas.md) | Gravação de operações financeiras selecionadas no assistente | [SPEC-235](contracts/SPEC-235.md) | FR-001 | CT-001 |
| [PB-36](../contracts/36-aprendizado.md) | Exclusão de compras do aprendizado em lote | [SPEC-236](contracts/SPEC-236.md) | FR-001 | CT-001 |
| [PB-37](../contracts/37-alertas.md) | Leitura de alertas financeiros em vários dispositivos | [SPEC-237](contracts/SPEC-237.md) | FR-001 | CT-001 |
| [PB-38](../contracts/38-abertura-cripto.md) | Histórico anterior ao saldo inicial de criptoativos | [SPEC-238](contracts/SPEC-238.md) | FR-001 | CT-001 |
| [PB-39](../contracts/39-ativacao.md) | Ativação conjunta de rotas de IA e cotas | [SPEC-239](contracts/SPEC-239.md) | FR-001 | CT-001 |

## Modelo físico · 20

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [MD-01](../data-model/01-chaves.md) | Chaves e integridade por workspace | [SPEC-301](database/SPEC-301.md) | FR-001 | CT-001 |
| [MD-02](../data-model/02-acesso.md) | Vínculos e acesso a recursos restritos | [SPEC-302](database/SPEC-302.md) | FR-001 | CT-001 |
| [MD-03](../data-model/03-papeis-sessoes.md) | Papéis por escopo e sessões | [SPEC-303](database/SPEC-303.md) | FR-001 | CT-001 |
| [MD-04](../data-model/04-lancamentos.md) | Integridade dos lançamentos financeiros | [SPEC-304](database/SPEC-304.md) | FR-001 | CT-001 |
| [MD-05](../data-model/05-contas.md) | Contas financeiras, contas contábeis e saldos | [SPEC-305](database/SPEC-305.md) | FR-001 | CT-001 |
| [MD-06](../data-model/06-precisao.md) | Precisão decimal na persistência | [SPEC-306](database/SPEC-306.md) | FR-001 | CT-001 |
| [MD-07](../data-model/07-criptoativos.md) | Posições de criptoativos por carteira | [SPEC-307](database/SPEC-307.md) | FR-001 | CT-001 |
| [MD-08](../data-model/08-cotacoes.md) | Cotações públicas e privadas | [SPEC-308](database/SPEC-308.md) | FR-001 | CT-001 |
| [MD-09](../data-model/09-compromissos.md) | Contas a pagar e a receber | [SPEC-309](database/SPEC-309.md) | FR-001 | CT-001 |
| [MD-10](../data-model/10-faturas.md) | Cartões, parcelas e revisões de faturas | [SPEC-310](database/SPEC-310.md) | FR-001 | CT-001 |
| [MD-11](../data-model/11-simulacoes.md) | Histórico de simulações salvas | [SPEC-311](database/SPEC-311.md) | FR-001 | CT-001 |
| [MD-12](../data-model/12-planejamento.md) | Orçamentos, projetos e metas | [SPEC-312](database/SPEC-312.md) | FR-001 | CT-001 |
| [MD-13](../data-model/13-metadados.md) | Metadados por tipo de documento | [SPEC-313](database/SPEC-313.md) | FR-001 | CT-001 |
| [MD-14](../data-model/14-geracoes.md) | Trechos e vetores entre gerações de busca | [SPEC-314](database/SPEC-314.md) | FR-001 | CT-001 |
| [MD-15](../data-model/15-memorias.md) | Memórias da IA e suas fontes | [SPEC-315](database/SPEC-315.md) | FR-001 | CT-001 |
| [MD-16](../data-model/16-consumo-ia.md) | Consumo e saldo das cotas de IA | [SPEC-316](database/SPEC-316.md) | FR-001 | CT-001 |
| [MD-17](../data-model/17-indicadores.md) | Indicadores e agregações do dashboard | [SPEC-317](database/SPEC-317.md) | FR-001 | CT-001 |
| [MD-18](../data-model/18-filas.md) | Filas e histórico de execução | [SPEC-318](database/SPEC-318.md) | FR-001 | CT-001 |
| [MD-19](../data-model/19-auditoria.md) | Auditoria e retenção | [SPEC-319](database/SPEC-319.md) | FR-001 | CT-001 |
| [MD-20](../data-model/20-configuracoes.md) | Configurações administrativas e cotas | [SPEC-320](database/SPEC-320.md) | FR-001 | CT-001 |

## Experiência · 45

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [UX-01](../ux/01-area-de-trabalho.md) | Área de trabalho para ações frequentes | [SPEC-401](experience/SPEC-401.md) | FR-001 | CT-001 |
| [UX-02](../ux/02-densidade.md) | Densidade visual de listas e formulários | [SPEC-402](experience/SPEC-402.md) | FR-001 | CT-001 |
| [UX-03](../ux/03-dashboard.md) | Prioridade dos indicadores no dashboard | [SPEC-403](experience/SPEC-403.md) | FR-001 | CT-001 |
| [UX-04](../ux/04-objetivos.md) | Escolha de objetivos na configuração inicial | [SPEC-404](experience/SPEC-404.md) | FR-001 | CT-001 |
| [UX-05](../ux/05-saldo-inicial.md) | Saldo inicial da primeira conta | [SPEC-405](experience/SPEC-405.md) | FR-001 | CT-001 |
| [UX-06](../ux/06-revisao-importacao.md) | Revisão de importações com pendências | [SPEC-406](experience/SPEC-406.md) | FR-001 | CT-001 |
| [UX-07](../ux/07-conciliacao.md) | Conciliação de pagamentos agrupados | [SPEC-407](experience/SPEC-407.md) | FR-001 | CT-001 |
| [UX-08](../ux/08-diferenca.md) | Pagamento ou recebimento abaixo do valor em aberto | [SPEC-408](experience/SPEC-408.md) | FR-001 | CT-001 |
| [UX-09](../ux/09-fatura.md) | Conferência de fatura revisada | [SPEC-409](experience/SPEC-409.md) | FR-001 | CT-001 |
| [UX-10](../ux/10-recorrencias.md) | Pausa e encerramento de recorrências | [SPEC-410](experience/SPEC-410.md) | FR-001 | CT-001 |
| [UX-11](../ux/11-simulacao.md) | Comparação de compras à vista e parceladas | [SPEC-411](experience/SPEC-411.md) | FR-001 | CT-001 |
| [UX-12](../ux/12-orcamento.md) | Replanejamento do orçamento por categoria | [SPEC-412](experience/SPEC-412.md) | FR-001 | CT-001 |
| [UX-13](../ux/13-meta-projeto.md) | Meta vinculada a um projeto | [SPEC-413](experience/SPEC-413.md) | FR-001 | CT-001 |
| [UX-14](../ux/14-criptoativos.md) | Consulta de criptoativos em várias carteiras | [SPEC-414](experience/SPEC-414.md) | FR-001 | CT-001 |
| [UX-15](../ux/15-transferencia-cripto.md) | Registro de transferências entre carteiras | [SPEC-415](experience/SPEC-415.md) | FR-001 | CT-001 |
| [UX-16](../ux/16-comprovantes.md) | Conferência de comprovantes após leitura automática | [SPEC-416](experience/SPEC-416.md) | FR-001 | CT-001 |
| [UX-17](../ux/17-esclarecimentos.md) | Esclarecimento de lançamentos no assistente | [SPEC-417](experience/SPEC-417.md) | FR-001 | CT-001 |
| [UX-18](../ux/18-personalizacao.md) | Controles de personalização do assistente | [SPEC-418](experience/SPEC-418.md) | FR-001 | CT-001 |
| [UX-19](../ux/19-suporte.md) | Lista de suporte do administrador geral | [SPEC-419](experience/SPEC-419.md) | FR-001 | CT-001 |
| [UX-20](../ux/20-feedback-ia.md) | Painel administrativo de feedback da IA | [SPEC-420](experience/SPEC-420.md) | FR-001 | CT-001 |
| [UX-21](../ux/21-alertas.md) | Preferências de alertas e resumos | [SPEC-421](experience/SPEC-421.md) | FR-001 | CT-001 |
| [UX-22](../ux/22-saude-financeira.md) | Detalhes da saúde financeira | [SPEC-422](experience/SPEC-422.md) | FR-001 | CT-001 |
| [UX-23](../ux/23-acesso.md) | Revisão de acesso a recursos compartilhados | [SPEC-423](experience/SPEC-423.md) | FR-001 | CT-001 |
| [UX-24](../ux/24-privacidade-feedback.md) | Limites de divulgação do feedback da IA | [SPEC-424](experience/SPEC-424.md) | FR-001 | CT-001 |
| [UX-25](../ux/25-paleta.md) | Paleta compartilhada nos temas claro e escuro | [SPEC-425](experience/SPEC-425.md) | FR-001 | CT-001 |
| [UX-26](../ux/26-consultas-cotacoes.md) | Limites para consultas adicionais de cotações | [SPEC-426](experience/SPEC-426.md) | FR-001 | CT-001 |
| [UX-27](../ux/27-exclusao-espacos.md) | Prazo operacional para exclusão de espaços | [SPEC-427](experience/SPEC-427.md) | FR-001 | CT-001 |
| [UX-28](../ux/28-recuperacao.md) | Janela de recuperação do banco e dos documentos | [SPEC-428](experience/SPEC-428.md) | FR-001 | CT-001 |
| [UX-29](../ux/29-auditoria.md) | Retenção dos registros de auditoria | [SPEC-429](experience/SPEC-429.md) | FR-001 | CT-001 |
| [UX-30](../ux/30-cotas-ia.md) | Disponibilidade do assistente e cotas de IA | [SPEC-430](experience/SPEC-430.md) | FR-001 | CT-001 |
| [UX-31](../ux/31-alertas-cripto.md) | Ativação de alertas de preço de criptoativos | [SPEC-431](experience/SPEC-431.md) | FR-001 | CT-001 |
| [UX-32](../ux/32-alertas-planejamento.md) | Alertas de orçamento, metas e projetos | [SPEC-432](experience/SPEC-432.md) | FR-001 | CT-001 |
| [UX-33](../ux/33-devolucoes.md) | Devoluções de transferências em trânsito | [SPEC-433](experience/SPEC-433.md) | FR-001 | CT-001 |
| [UX-34](../ux/34-primeira-fatura.md) | Primeira fatura de uma compra parcelada | [SPEC-434](experience/SPEC-434.md) | FR-001 | CT-001 |
| [UX-35](../ux/35-criacao-recorrencias.md) | Cadastro de recorrências já existentes | [SPEC-435](experience/SPEC-435.md) | FR-001 | CT-001 |
| [UX-36](../ux/36-cotacoes-manuais.md) | Substituição de cotações manuais | [SPEC-436](experience/SPEC-436.md) | FR-001 | CT-001 |
| [UX-37](../ux/37-cadastro-cripto.md) | Cadastro de carteiras, ativos e fontes de preço | [SPEC-437](experience/SPEC-437.md) | FR-001 | CT-001 |
| [UX-38](../ux/38-cadastros.md) | Criação de cadastros durante o preenchimento | [SPEC-438](experience/SPEC-438.md) | FR-001 | CT-001 |
| [UX-39](../ux/39-lembretes-documentais.md) | Revisão de lembretes após mudança documental | [SPEC-439](experience/SPEC-439.md) | FR-001 | CT-001 |
| [UX-40](../ux/40-memorias.md) | Exclusão de memórias pessoais em lote | [SPEC-440](experience/SPEC-440.md) | FR-001 | CT-001 |
| [UX-41](../ux/41-gastos-incomuns.md) | Alertas de gastos incomuns | [SPEC-441](experience/SPEC-441.md) | FR-001 | CT-001 |
| [UX-42](../ux/42-simulacoes-salvas.md) | Simulações salvas após perda de acesso | [SPEC-442](experience/SPEC-442.md) | FR-001 | CT-001 |
| [UX-43](../ux/43-encerramento-projetos.md) | Encerramento de projetos com pendências | [SPEC-443](experience/SPEC-443.md) | FR-001 | CT-001 |
| [UX-44](../ux/44-orcamentos-recorrentes.md) | Alterações em orçamentos recorrentes | [SPEC-444](experience/SPEC-444.md) | FR-001 | CT-001 |
| [UX-45](../ux/45-moeda-referencia.md) | Alteração da moeda de referência | [SPEC-445](experience/SPEC-445.md) | FR-001 | CT-001 |

## Arquiteturas · 12

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [ARQ-01](../architecture/ARQ-01-solution.md) | Arquitetura da solução | [SPEC-021](architecture/SPEC-021.md) | FR-001 | CT-001 |
| [ARQ-02](../architecture/ARQ-02-backend.md) | Arquitetura do backend | [SPEC-022](architecture/SPEC-022.md) | FR-001 | CT-001 |
| [ARQ-03](../architecture/ARQ-03-grpc.md) | Comunicação e contratos gRPC | [SPEC-023](architecture/SPEC-023.md) | FR-001 | CT-001 |
| [ARQ-04](../architecture/ARQ-04-data.md) | Arquitetura de dados | [SPEC-024](architecture/SPEC-024.md) | FR-001 | CT-001 |
| [ARQ-05](../architecture/ARQ-05-financial.md) | Motor financeiro | [SPEC-025](architecture/SPEC-025.md) | FR-001 | CT-001 |
| [ARQ-06](../architecture/ARQ-06-ai.md) | Arquitetura de inteligência artificial | [SPEC-026](architecture/SPEC-026.md) | FR-001 | CT-001 |
| [ARQ-07](../architecture/ARQ-07-memory.md) | Memória e personalização | [SPEC-027](architecture/SPEC-027.md) | FR-001 | CT-001 |
| [ARQ-08](../architecture/ARQ-08-documents.md) | Arquitetura documental e RAG | [SPEC-028](architecture/SPEC-028.md) | FR-001 | CT-001 |
| [ARQ-09](../architecture/ARQ-09-events.md) | Eventos e processamento assíncrono | [SPEC-029](architecture/SPEC-029.md) | FR-001 | CT-001 |
| [ARQ-10](../architecture/ARQ-10-security.md) | Segurança e privacidade | [SPEC-030](architecture/SPEC-030.md) | FR-001 | CT-001 |
| [ARQ-11](../architecture/ARQ-11-clients.md) | Arquitetura dos clientes | [SPEC-031](architecture/SPEC-031.md) | FR-001 | CT-001 |
| [ARQ-12](../architecture/ARQ-12-operations.md) | Infraestrutura e operações | [SPEC-032](architecture/SPEC-032.md) | FR-001 | CT-001 |

## Revisão intermediária · 12

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [REV-01](../architecture/REVIEW.md) | Consolidar os workers inicialmente | [SPEC-033](architecture/SPEC-033.md) | FR-001 | CT-001 |
| [REV-02](../architecture/REVIEW.md) | Complexidade proporcional ao módulo | [SPEC-033](architecture/SPEC-033.md) | FR-002 | CT-002 |
| [REV-03](../architecture/REVIEW.md) | Propriedade das responsabilidades | [SPEC-033](architecture/SPEC-033.md) | FR-003 | CT-003 |
| [REV-04](../architecture/REVIEW.md) | Permissões por recurso | [SPEC-033](architecture/SPEC-033.md) | FR-004 | CT-004 |
| [REV-05](../architecture/REVIEW.md) | Funcionamento degradado sem LLM externo | [SPEC-033](architecture/SPEC-033.md) | FR-005 | CT-005 |
| [REV-06](../architecture/REVIEW.md) | Governança dos recursos computacionais | [SPEC-033](architecture/SPEC-033.md) | FR-006 | CT-006 |
| [REV-07](../architecture/REVIEW.md) | Versionamento de configurações críticas | [SPEC-033](architecture/SPEC-033.md) | FR-007 | CT-007 |
| [REV-08](../architecture/REVIEW.md) | Ampliação da idempotência | [SPEC-033](architecture/SPEC-033.md) | FR-008 | CT-008 |
| [REV-09](../architecture/REVIEW.md) | Benchmark do BGE-M3 | [SPEC-033](architecture/SPEC-033.md) | FR-009 | CT-009 |
| [REV-10](../architecture/REVIEW.md) | Cadastros globais e personalizados | [SPEC-033](architecture/SPEC-033.md) | FR-010 | CT-010 |
| [REV-11](../architecture/REVIEW.md) | Versões intermediárias utilizáveis | [SPEC-033](architecture/SPEC-033.md) | FR-011 | CT-011 |
| [REV-12](../architecture/REVIEW.md) | Documentação modular e versionada | [SPEC-033](architecture/SPEC-033.md) | FR-012 | CT-012 |

## Decisões de arquitetura · 388

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [ADR-001](../adr/ADR-001.md) | ARQ-01 · Client-server online-only | [SPEC-501](architecture/SPEC-501.md) | FR-001 | CT-001 |
| [ADR-002](../adr/ADR-002.md) | ARQ-02 · Monólito modular Python | [SPEC-501](architecture/SPEC-501.md) | FR-002 | CT-002 |
| [ADR-003](../adr/ADR-003.md) | ARQ-03 · Comunicação gRPC e Protobuf | [SPEC-501](architecture/SPEC-501.md) | FR-003 | CT-003 |
| [ADR-004](../adr/ADR-004.md) | ARQ-04 · Multitenancy por workspace | [SPEC-501](architecture/SPEC-501.md) | FR-004 | CT-004 |
| [ADR-005](../adr/ADR-005.md) | ARQ-01 · AWS com infraestrutura enxuta | [SPEC-505](operations/SPEC-505.md) | FR-001 | CT-001 |
| [ADR-006](../adr/ADR-006.md) | ARQ-04 · RDS PostgreSQL e pgvector | [SPEC-505](operations/SPEC-505.md) | FR-002 | CT-002 |
| [ADR-007](../adr/ADR-007.md) | ARQ-04 · S3 em produção e emulação local | [SPEC-505](operations/SPEC-505.md) | FR-003 | CT-003 |
| [ADR-008](../adr/ADR-008.md) | ARQ-04 · Fila persistente PostgreSQL | [SPEC-505](operations/SPEC-505.md) | FR-004 | CT-004 |
| [ADR-009](../adr/ADR-009.md) | ARQ-04 · Arquitetura orientada a eventos | [SPEC-505](operations/SPEC-505.md) | FR-005 | CT-005 |
| [ADR-010](../adr/ADR-010.md) | ARQ-02 · Abstração de provedores de IA | [SPEC-510](intelligence/SPEC-510.md) | FR-001 | CT-001 |
| [ADR-011](../adr/ADR-011.md) | ARQ-01 · Amazon Bedrock como provedor prioritário | [SPEC-510](intelligence/SPEC-510.md) | FR-002 | CT-002 |
| [ADR-012](../adr/ADR-012.md) | ARQ-01 · BAAI/bge-m3 self-hosted | [SPEC-510](intelligence/SPEC-510.md) | FR-003 | CT-003 |
| [ADR-013](../adr/ADR-013.md) | ARQ-05.01 · Partidas dobradas internas | [SPEC-513](financial/SPEC-513.md) | FR-001 | CT-001 |
| [ADR-014](../adr/ADR-014.md) | ARQ-05.02 · Ledger lógico unificado por workspace | [SPEC-513](financial/SPEC-513.md) | FR-002 | CT-002 |
| [ADR-015](../adr/ADR-015.md) | ARQ-05.03 · Operação, lançamento e partida | [SPEC-513](financial/SPEC-513.md) | FR-003 | CT-003 |
| [ADR-016](../adr/ADR-016.md) | ARQ-05.04 · Ledger como fonte oficial dos saldos | [SPEC-513](financial/SPEC-513.md) | FR-004 | CT-004 |
| [ADR-017](../adr/ADR-017.md) | ARQ-05.05 · Materialização síncrona dos saldos atuais | [SPEC-513](financial/SPEC-513.md) | FR-005 | CT-005 |
| [ADR-018](../adr/ADR-018.md) | ARQ-05.06.1 · Saldos históricos sob demanda | [SPEC-513](financial/SPEC-513.md) | FR-006 | CT-006 |
| [ADR-019](../adr/ADR-019.md) | ARQ-05.06.2 · Rastreabilidade temporal dos saldos | [SPEC-513](financial/SPEC-513.md) | FR-007 | CT-007 |
| [ADR-020](../adr/ADR-020.md) | ARQ-05.07 · Competência e caixa no mesmo ledger | [SPEC-520](financial/SPEC-520.md) | FR-001 | CT-001 |
| [ADR-021](../adr/ADR-021.md) | ARQ-05.08 · Data de efeito explícita por lançamento | [SPEC-520](financial/SPEC-520.md) | FR-002 | CT-002 |
| [ADR-022](../adr/ADR-022.md) | ARQ-05.09 · Estados financeiros por responsabilidade | [SPEC-520](financial/SPEC-520.md) | FR-003 | CT-003 |
| [ADR-023](../adr/ADR-023.md) | ARQ-05.10 · Operações retroativas e atualização seletiva | [SPEC-520](financial/SPEC-520.md) | FR-004 | CT-004 |
| [ADR-024](../adr/ADR-024.md) | ARQ-05.11 · Correções, estornos e reversões vinculadas | [SPEC-520](financial/SPEC-520.md) | FR-005 | CT-005 |
| [ADR-025](../adr/ADR-025.md) | ARQ-05.12 · Conciliação por alocação de valores | [SPEC-520](financial/SPEC-520.md) | FR-006 | CT-006 |
| [ADR-026](../adr/ADR-026.md) | ARQ-05.13 · Recorrências com janela móvel e projeção complementar | [SPEC-526](financial/SPEC-526.md) | FR-001 | CT-001 |
| [ADR-027](../adr/ADR-027.md) | ARQ-05.14 · Materialização completa dos parcelamentos conhecidos | [SPEC-526](financial/SPEC-526.md) | FR-002 | CT-002 |
| [ADR-028](../adr/ADR-028.md) | ARQ-05.15 · Contas de crédito, cartões, limites e faturas | [SPEC-526](financial/SPEC-526.md) | FR-003 | CT-003 |
| [ADR-029](../adr/ADR-029.md) | ARQ-05.16 · Liquidações independentes e alocações N:M | [SPEC-526](financial/SPEC-526.md) | FR-004 | CT-004 |
| [ADR-030](../adr/ADR-030.md) | ARQ-05.17.1 · Balanceamento independente por moeda | [SPEC-530](financial/SPEC-530.md) | FR-001 | CT-001 |
| [ADR-031](../adr/ADR-031.md) | ARQ-05.17.2 · Gestão cambial global e por workspace | [SPEC-530](financial/SPEC-530.md) | FR-002 | CT-002 |
| [ADR-032](../adr/ADR-032.md) | ARQ-05.17.3 · Conversões vinculadas às alocações | [SPEC-530](financial/SPEC-530.md) | FR-003 | CT-003 |
| [ADR-033](../adr/ADR-033.md) | ARQ-05.17.4.1 · Indicadores cambiais derivados | [SPEC-530](financial/SPEC-530.md) | FR-004 | CT-004 |
| [ADR-034](../adr/ADR-034.md) | ARQ-05.17.4.2 · Custo médio ponderado móvel | [SPEC-530](financial/SPEC-530.md) | FR-005 | CT-005 |
| [ADR-035](../adr/ADR-035.md) | ARQ-05.17.5 · Consolidação multimoedas por indicador | [SPEC-530](financial/SPEC-530.md) | FR-006 | CT-006 |
| [ADR-036](../adr/ADR-036.md) | ARQ-05.17.6 · Histórico de cotações e contingência cambial | [SPEC-530](financial/SPEC-530.md) | FR-007 | CT-007 |
| [ADR-037](../adr/ADR-037.md) | ARQ-05.18 · Precisão monetária e arredondamento | [SPEC-530](financial/SPEC-530.md) | FR-008 | CT-008 |
| [ADR-038](../adr/ADR-038.md) | ARQ-05.19 · Componentes financeiros e agrupamento contábil | [SPEC-538](financial/SPEC-538.md) | FR-001 | CT-001 |
| [ADR-039](../adr/ADR-039.md) | ARQ-05.20 · Transferências próprias com trânsito seletivo | [SPEC-538](financial/SPEC-538.md) | FR-002 | CT-002 |
| [ADR-040](../adr/ADR-040.md) | ARQ-05.21 · Reservas virtuais por conta e moeda | [SPEC-538](financial/SPEC-538.md) | FR-003 | CT-003 |
| [ADR-041](../adr/ADR-041.md) | ARQ-05.22 · Saldo livre por horizonte configurável | [SPEC-538](financial/SPEC-538.md) | FR-004 | CT-004 |
| [ADR-042](../adr/ADR-042.md) | ARQ-05.23 · Fechamento opcional de períodos por conta | [SPEC-538](financial/SPEC-538.md) | FR-005 | CT-005 |
| [ADR-043](../adr/ADR-043.md) | ARQ-05.24 · Exclusão conforme a natureza e o estado do registro | [SPEC-538](financial/SPEC-538.md) | FR-006 | CT-006 |
| [ADR-044](../adr/ADR-044.md) | ARQ-05.25 · Idempotência e controle híbrido de concorrência | [SPEC-538](financial/SPEC-538.md) | FR-007 | CT-007 |
| [ADR-045](../adr/ADR-045.md) | ARQ-05.26 · Vínculos por valor entre planos e fatos financeiros | [SPEC-545](financial/SPEC-545.md) | FR-001 | CT-001 |
| [ADR-046](../adr/ADR-046.md) | ARQ-05.27 · Propostas de IA com prévia versionada e confirmação | [SPEC-545](financial/SPEC-545.md) | FR-002 | CT-002 |
| [ADR-047](../adr/ADR-047.md) | ARQ-05.28 · Integração futura de financiamentos e investimentos | [SPEC-547](financial/SPEC-547.md) | FR-001 | CT-001 |
| [ADR-048](../adr/ADR-048.md) | ARQ-05.29 · Datas civis e fusos financeiros por contexto | [SPEC-548](financial/SPEC-548.md) | FR-001 | CT-001 |
| [ADR-049](../adr/ADR-049.md) | ARQ-05.30 · Catálogo de criptoativos compartilhado no workspace | [SPEC-549](financial/SPEC-549.md) | FR-001 | CT-001 |
| [ADR-050](../adr/ADR-050.md) | ARQ-05.31 · Carteiras por local de guarda com múltiplos ativos e redes | [SPEC-549](financial/SPEC-549.md) | FR-002 | CT-002 |
| [ADR-051](../adr/ADR-051.md) | ARQ-05.32 · Escala decimal por criptoativo | [SPEC-549](financial/SPEC-549.md) | FR-003 | CT-003 |
| [ADR-052](../adr/ADR-052.md) | ARQ-05.33 · Compras, vendas e trocas de criptoativos como operações compostas | [SPEC-549](financial/SPEC-549.md) | FR-004 | CT-004 |
| [ADR-053](../adr/ADR-053.md) | ARQ-05.34 · Transferências de criptoativos com taxas discriminadas | [SPEC-549](financial/SPEC-549.md) | FR-005 | CT-005 |
| [ADR-054](../adr/ADR-054.md) | ARQ-05.35 · Cotações manuais multimoedas para criptoativos | [SPEC-549](financial/SPEC-549.md) | FR-006 | CT-006 |
| [ADR-055](../adr/ADR-055.md) | ARQ-05.36 · Partidas auxiliares de quantidade e consolidação patrimonial | [SPEC-549](financial/SPEC-549.md) | FR-007 | CT-007 |
| [ADR-056](../adr/ADR-056.md) | ARQ-06.01 · Orquestração híbrida de pedidos de IA | [SPEC-556](intelligence/SPEC-556.md) | FR-001 | CT-001 |
| [ADR-057](../adr/ADR-057.md) | ARQ-06.02 · Roteamento de modelos generativos por tarefa | [SPEC-556](intelligence/SPEC-556.md) | FR-002 | CT-002 |
| [ADR-058](../adr/ADR-058.md) | ARQ-06.03 · Avaliação de modelos com casos versionados por tarefa | [SPEC-556](intelligence/SPEC-556.md) | FR-003 | CT-003 |
| [ADR-059](../adr/ADR-059.md) | ARQ-06.04 · Critérios mínimos independentes por tarefa | [SPEC-556](intelligence/SPEC-556.md) | FR-004 | CT-004 |
| [ADR-060](../adr/ADR-060.md) | ARQ-06.05 · Ativação administrativa de rotas de IA por tarefa e ambiente | [SPEC-556](intelligence/SPEC-556.md) | FR-005 | CT-005 |
| [ADR-061](../adr/ADR-061.md) | ARQ-06.06 · Reserva prévia do orçamento de inferência por tentativa | [SPEC-561](intelligence/SPEC-561.md) | FR-001 | CT-001 |
| [ADR-062](../adr/ADR-062.md) | ARQ-06.07 · Conciliação automática do consumo de IA com revisão de exceções | [SPEC-561](intelligence/SPEC-561.md) | FR-002 | CT-002 |
| [ADR-063](../adr/ADR-063.md) | ARQ-06.08 · Limites de execução de IA por tarefa | [SPEC-561](intelligence/SPEC-561.md) | FR-003 | CT-003 |
| [ADR-064](../adr/ADR-064.md) | ARQ-06.09 · Catálogo de ferramentas de IA com seleção por etapa | [SPEC-561](intelligence/SPEC-561.md) | FR-004 | CT-004 |
| [ADR-065](../adr/ADR-065.md) | ARQ-06.10 · Validação comum dos contratos de ferramentas e regras por domínio | [SPEC-561](intelligence/SPEC-561.md) | FR-005 | CT-005 |
| [ADR-066](../adr/ADR-066.md) | ARQ-06.11 · Esclarecimento guiado de pedidos ambíguos | [SPEC-566](intelligence/SPEC-566.md) | FR-001 | CT-001 |
| [ADR-067](../adr/ADR-067.md) | ARQ-06.12 · Matriz de privacidade por tarefa, ferramenta e provedor | [SPEC-566](intelligence/SPEC-566.md) | FR-002 | CT-002 |
| [ADR-068](../adr/ADR-068.md) | ARQ-06.13 · Referências temporárias por pedido | [SPEC-566](intelligence/SPEC-566.md) | FR-003 | CT-003 |
| [ADR-069](../adr/ADR-069.md) | ARQ-06.14 · Continuidade manual de pedidos incompletos | [SPEC-566](intelligence/SPEC-566.md) | FR-004 | CT-004 |
| [ADR-070](../adr/ADR-070.md) | ARQ-06.15 · Descarte de respostas tardias após a transição manual | [SPEC-566](intelligence/SPEC-566.md) | FR-005 | CT-005 |
| [ADR-071](../adr/ADR-071.md) | ARQ-06.16 · Exceções por tarefa para modelos sem revisão identificável | [SPEC-571](intelligence/SPEC-571.md) | FR-001 | CT-001 |
| [ADR-072](../adr/ADR-072.md) | ARQ-06.17 · Expiração automática das exceções de revisão de modelo | [SPEC-571](intelligence/SPEC-571.md) | FR-002 | CT-002 |
| [ADR-073](../adr/ADR-073.md) | ARQ-06.18 · Avaliação inicial no Amazon Bedrock e expansão por necessidade | [SPEC-571](intelligence/SPEC-571.md) | FR-003 | CT-003 |
| [ADR-074](../adr/ADR-074.md) | ARQ-06.19 · Triagem e avaliação completa de modelos por tarefa | [SPEC-571](intelligence/SPEC-571.md) | FR-004 | CT-004 |
| [ADR-075](../adr/ADR-075.md) | ARQ-06.20 · Casos reservados para validação final | [SPEC-571](intelligence/SPEC-571.md) | FR-005 | CT-005 |
| [ADR-076](../adr/ADR-076.md) | ARQ-06.21 · Repetições por risco na avaliação de estabilidade | [SPEC-571](intelligence/SPEC-571.md) | FR-006 | CT-006 |
| [ADR-077](../adr/ADR-077.md) | ARQ-06.22 · Prioridade da escolha explícita no pedido atual | [SPEC-577](intelligence/SPEC-577.md) | FR-001 | CT-001 |
| [ADR-078](../adr/ADR-078.md) | ARQ-06.23 · Destaque do cartão preferido sem pré-seleção | [SPEC-577](intelligence/SPEC-577.md) | FR-002 | CT-002 |
| [ADR-079](../adr/ADR-079.md) | ARQ-06.24 · Referências junto às afirmações documentais | [SPEC-577](intelligence/SPEC-577.md) | FR-003 | CT-003 |
| [ADR-080](../adr/ADR-080.md) | ARQ-06.25 · Apresentação de divergências entre fontes documentais | [SPEC-577](intelligence/SPEC-577.md) | FR-004 | CT-004 |
| [ADR-081](../adr/ADR-081.md) | ARQ-06.26 · Conferência guiada de comprovantes e lançamentos | [SPEC-577](intelligence/SPEC-577.md) | FR-005 | CT-005 |
| [ADR-082](../adr/ADR-082.md) | ARQ-06.27 · Análises extensas do assistente em segundo plano | [SPEC-577](intelligence/SPEC-577.md) | FR-006 | CT-006 |
| [ADR-083](../adr/ADR-083.md) | ARQ-06.28 · Instante de referência das análises em segundo plano | [SPEC-577](intelligence/SPEC-577.md) | FR-007 | CT-007 |
| [ADR-084](../adr/ADR-084.md) | ARQ-06.29 · Reaproveitamento seletivo na atualização de análises | [SPEC-577](intelligence/SPEC-577.md) | FR-008 | CT-008 |
| [ADR-085](../adr/ADR-085.md) | ARQ-06.30 · Resumo das mudanças entre análises | [SPEC-577](intelligence/SPEC-577.md) | FR-009 | CT-009 |
| [ADR-086](../adr/ADR-086.md) | ARQ-06.31 · Interfaces MCP segregadas para administração e usuários | [SPEC-586](intelligence/SPEC-586.md) | FR-001 | CT-001 |
| [ADR-087](../adr/ADR-087.md) | ARQ-06.32 · Cotações diárias de moedas e criptoativos | [SPEC-586](intelligence/SPEC-586.md) | FR-002 | CT-002 |
| [ADR-088](../adr/ADR-088.md) | ARQ-06.33 · Configuração inicial adaptativa do espaço pessoal | [SPEC-586](intelligence/SPEC-586.md) | FR-003 | CT-003 |
| [ADR-089](../adr/ADR-089.md) | ARQ-06.34 · Guardrails comuns e versionados por finalidade | [SPEC-586](intelligence/SPEC-586.md) | FR-004 | CT-004 |
| [ADR-090](../adr/ADR-090.md) | ARQ-06.35 · Avaliação estruturada das respostas do assistente | [SPEC-586](intelligence/SPEC-586.md) | FR-005 | CT-005 |
| [ADR-091](../adr/ADR-091.md) | ARQ-07.01 · Sugestões de baixo impacto com base em padrões inferidos | [SPEC-591](intelligence/SPEC-591.md) | FR-001 | CT-001 |
| [ADR-092](../adr/ADR-092.md) | ARQ-07.02 · Critérios de confiança por tipo de sugestão | [SPEC-591](intelligence/SPEC-591.md) | FR-002 | CT-002 |
| [ADR-093](../adr/ADR-093.md) | ARQ-07.03 · Reavaliação de padrões por eventos e validade temporal | [SPEC-591](intelligence/SPEC-591.md) | FR-003 | CT-003 |
| [ADR-094](../adr/ADR-094.md) | ARQ-07.04 · Orientações temporárias de apresentação por pedido ou conversa | [SPEC-591](intelligence/SPEC-591.md) | FR-004 | CT-004 |
| [ADR-095](../adr/ADR-095.md) | ARQ-07.05 · Preferências pessoais de apresentação por workspace | [SPEC-591](intelligence/SPEC-591.md) | FR-005 | CT-005 |
| [ADR-096](../adr/ADR-096.md) | ARQ-07.06 · Compartilhamento explícito de regras de classificação | [SPEC-591](intelligence/SPEC-591.md) | FR-006 | CT-006 |
| [ADR-097](../adr/ADR-097.md) | ARQ-07.07 · Preferência pessoal para conflitos recorrentes de classificação | [SPEC-591](intelligence/SPEC-591.md) | FR-007 | CT-007 |
| [ADR-098](../adr/ADR-098.md) | ARQ-07.08 · Central Minhas Memórias e controles na conversa | [SPEC-591](intelligence/SPEC-591.md) | FR-008 | CT-008 |
| [ADR-099](../adr/ADR-099.md) | ARQ-07.09 · Bloqueio pessoal de sugestões após excluir uma memória | [SPEC-599](intelligence/SPEC-599.md) | FR-001 | CT-001 |
| [ADR-100](../adr/ADR-100.md) | ARQ-07.10 · Sugestão pontual durante um bloqueio pessoal | [SPEC-599](intelligence/SPEC-599.md) | FR-002 | CT-002 |
| [ADR-101](../adr/ADR-101.md) | ARQ-07.11 · Prioridade das memórias opcionais por tarefa | [SPEC-599](intelligence/SPEC-599.md) | FR-003 | CT-003 |
| [ADR-102](../adr/ADR-102.md) | ARQ-07.12 · Intervalo por tipo para repetir sugestões ignoradas | [SPEC-599](intelligence/SPEC-599.md) | FR-004 | CT-004 |
| [ADR-103](../adr/ADR-103.md) | ARQ-07.13 · No máximo uma sugestão proativa opcional por interação | [SPEC-599](intelligence/SPEC-599.md) | FR-005 | CT-005 |
| [ADR-104](../adr/ADR-104.md) | ARQ-07.14 · Pausa pessoal das sugestões proativas por workspace | [SPEC-599](intelligence/SPEC-599.md) | FR-006 | CT-006 |
| [ADR-105](../adr/ADR-105.md) | ARQ-07.15 · Suspensão do aprendizado de padrões pessoais por workspace | [SPEC-599](intelligence/SPEC-599.md) | FR-007 | CT-007 |
| [ADR-106](../adr/ADR-106.md) | ARQ-07.16 · Data da compra e primeiro registro no aprendizado pessoal | [SPEC-606](intelligence/SPEC-606.md) | FR-001 | CT-001 |
| [ADR-107](../adr/ADR-107.md) | ARQ-07.17 · Primeiro registro efetivo de uma compra importada | [SPEC-606](intelligence/SPEC-606.md) | FR-002 | CT-002 |
| [ADR-108](../adr/ADR-108.md) | ARQ-07.18 · Exclusão individual de uma compra do aprendizado pessoal | [SPEC-606](intelligence/SPEC-606.md) | FR-003 | CT-003 |
| [ADR-109](../adr/ADR-109.md) | ARQ-07.19 · Revisão das exclusões individuais em Minhas Memórias | [SPEC-606](intelligence/SPEC-606.md) | FR-004 | CT-004 |
| [ADR-110](../adr/ADR-110.md) | ARQ-07.20 · Participação explícita de compras compartilhadas no aprendizado pessoal | [SPEC-606](intelligence/SPEC-606.md) | FR-005 | CT-005 |
| [ADR-111](../adr/ADR-111.md) | ARQ-07.21 · Parte individual confirmada nas inferências sobre compras compartilhadas | [SPEC-606](intelligence/SPEC-606.md) | FR-006 | CT-006 |
| [ADR-112](../adr/ADR-112.md) | ARQ-07.22 · Cobertura das médias pessoais de compras compartilhadas | [SPEC-606](intelligence/SPEC-606.md) | FR-007 | CT-007 |
| [ADR-113](../adr/ADR-113.md) | ARQ-07.23 · Comparação de médias pessoais entre períodos com coberturas diferentes | [SPEC-606](intelligence/SPEC-606.md) | FR-008 | CT-008 |
| [ADR-114](../adr/ADR-114.md) | ARQ-08.01 · Busca textual provisória para documentos de tipo incerto | [SPEC-614](document/SPEC-614.md) | FR-001 | CT-001 |
| [ADR-115](../adr/ADR-115.md) | ARQ-08.02 · Classificação documental por confiança e evidências | [SPEC-614](document/SPEC-614.md) | FR-002 | CT-002 |
| [ADR-116](../adr/ADR-116.md) | ARQ-08.03 · Divisão sugerida de PDFs com revisão humana | [SPEC-614](document/SPEC-614.md) | FR-003 | CT-003 |
| [ADR-117](../adr/ADR-117.md) | ARQ-08.04 · Reprocessamento seletivo após correção do tipo documental | [SPEC-614](document/SPEC-614.md) | FR-004 | CT-004 |
| [ADR-118](../adr/ADR-118.md) | ARQ-08.05 · Plano de atualização do acervo por impacto | [SPEC-614](document/SPEC-614.md) | FR-005 | CT-005 |
| [ADR-119](../adr/ADR-119.md) | ARQ-08.06 · Lote piloto para atualizações documentais de grande impacto | [SPEC-614](document/SPEC-614.md) | FR-006 | CT-006 |
| [ADR-120](../adr/ADR-120.md) | ARQ-08.07 · Isolamento dos resultados do piloto documental | [SPEC-614](document/SPEC-614.md) | FR-007 | CT-007 |
| [ADR-121](../adr/ADR-121.md) | ARQ-08.08 · Reversão documental com retenção temporária da geração anterior | [SPEC-621](document/SPEC-621.md) | FR-001 | CT-001 |
| [ADR-122](../adr/ADR-122.md) | ARQ-08.09 · OCR seletivo por página em PDFs mistos | [SPEC-621](document/SPEC-621.md) | FR-002 | CT-002 |
| [ADR-123](../adr/ADR-123.md) | ARQ-08.10 · Revisão por campo após leitura incerta no OCR | [SPEC-621](document/SPEC-621.md) | FR-003 | CT-003 |
| [ADR-124](../adr/ADR-124.md) | ARQ-08.11 · Preservação de correções humanas no reprocessamento documental | [SPEC-621](document/SPEC-621.md) | FR-004 | CT-004 |
| [ADR-125](../adr/ADR-125.md) | ARQ-08.12 · Reconstrução de tabelas por continuidade entre páginas | [SPEC-621](document/SPEC-621.md) | FR-005 | CT-005 |
| [ADR-126](../adr/ADR-126.md) | ARQ-08.13 · Blocos de linhas com acesso individual em tabelas extensas | [SPEC-621](document/SPEC-621.md) | FR-006 | CT-006 |
| [ADR-127](../adr/ADR-127.md) | ARQ-08.14 · Referências explícitas entre cláusulas da mesma versão | [SPEC-621](document/SPEC-621.md) | FR-007 | CT-007 |
| [ADR-128](../adr/ADR-128.md) | ARQ-08.15 · Vínculos sugeridos entre contratos e aditivos com confirmação humana | [SPEC-621](document/SPEC-621.md) | FR-008 | CT-008 |
| [ADR-129](../adr/ADR-129.md) | ARQ-08.16 · Histórico de alterações contratuais por cláusula e assunto | [SPEC-629](document/SPEC-629.md) | FR-001 | CT-001 |
| [ADR-130](../adr/ADR-130.md) | ARQ-08.17 · Escolha do usuário ao reenviar um arquivo idêntico | [SPEC-629](document/SPEC-629.md) | FR-002 | CT-002 |
| [ADR-131](../adr/ADR-131.md) | ARQ-08.18 · Reutilização física de originais idênticos no mesmo workspace | [SPEC-629](document/SPEC-629.md) | FR-003 | CT-003 |
| [ADR-132](../adr/ADR-132.md) | ARQ-08.19 · Sugestão de nova versão documental com confirmação humana | [SPEC-629](document/SPEC-629.md) | FR-004 | CT-004 |
| [ADR-133](../adr/ADR-133.md) | ARQ-08.20 · Escolha explícita da versão de referência para busca e RAG | [SPEC-629](document/SPEC-629.md) | FR-005 | CT-005 |
| [ADR-134](../adr/ADR-134.md) | ARQ-08.21 · Prioridades da busca híbrida por perfil e consulta | [SPEC-629](document/SPEC-629.md) | FR-006 | CT-006 |
| [ADR-135](../adr/ADR-135.md) | ARQ-08.22 · Consolidação de trechos sobrepostos no contexto da IA | [SPEC-629](document/SPEC-629.md) | FR-007 | CT-007 |
| [ADR-136](../adr/ADR-136.md) | ARQ-08.23 · Recuperação seletiva de trechos vizinhos por perfil | [SPEC-636](document/SPEC-636.md) | FR-001 | CT-001 |
| [ADR-137](../adr/ADR-137.md) | ARQ-08.24 · Cobertura por fonte e critério em comparações documentais | [SPEC-636](document/SPEC-636.md) | FR-002 | CT-002 |
| [ADR-138](../adr/ADR-138.md) | ARQ-08.25 · Busca complementar direcionada a lacunas em comparações | [SPEC-636](document/SPEC-636.md) | FR-003 | CT-003 |
| [ADR-139](../adr/ADR-139.md) | ARQ-08.26 · Pares de cenários com trechos semelhantes por perfil documental | [SPEC-636](document/SPEC-636.md) | FR-004 | CT-004 |
| [ADR-140](../adr/ADR-140.md) | ARQ-08.27 · Resultados individuais e taxa de acerto por par de cenários | [SPEC-636](document/SPEC-636.md) | FR-005 | CT-005 |
| [ADR-141](../adr/ADR-141.md) | ARQ-08.28 · Comparação de configurações nos pares conclusivos comuns | [SPEC-636](document/SPEC-636.md) | FR-006 | CT-006 |
| [ADR-142](../adr/ADR-142.md) | ARQ-08.29 · Avaliação de resumos com e sem instruções indevidas | [SPEC-636](document/SPEC-636.md) | FR-007 | CT-007 |
| [ADR-143](../adr/ADR-143.md) | ARQ-08.30 · Verificação das versões na recuperação documental com mudança e reversão | [SPEC-636](document/SPEC-636.md) | FR-008 | CT-008 |
| [ADR-144](../adr/ADR-144.md) | ARQ-09.01 · Ordenação de eventos por recurso e consumidor | [SPEC-644](automation/SPEC-644.md) | FR-001 | CT-001 |
| [ADR-145](../adr/ADR-145.md) | ARQ-09.02 · Recuperação direcionada de eventos anteriores obrigatórios | [SPEC-644](automation/SPEC-644.md) | FR-002 | CT-002 |
| [ADR-146](../adr/ADR-146.md) | ARQ-09.03 · Retenção de eventos por categoria para recuperação | [SPEC-644](automation/SPEC-644.md) | FR-003 | CT-003 |
| [ADR-147](../adr/ADR-147.md) | ARQ-09.04 · Registro individual de entrega por evento e consumidor | [SPEC-644](automation/SPEC-644.md) | FR-004 | CT-004 |
| [ADR-148](../adr/ADR-148.md) | ARQ-09.05 · Confirmação atômica de efeitos locais no PostgreSQL | [SPEC-644](automation/SPEC-644.md) | FR-005 | CT-005 |
| [ADR-149](../adr/ADR-149.md) | ARQ-09.06 · Verificação de resultados incertos conforme as garantias do provedor | [SPEC-644](automation/SPEC-644.md) | FR-006 | CT-006 |
| [ADR-150](../adr/ADR-150.md) | ARQ-09.07 · Circuit breaker por operação da integração e escopo da falha | [SPEC-650](automation/SPEC-650.md) | FR-001 | CT-001 |
| [ADR-151](../adr/ADR-151.md) | ARQ-09.08 · Estado compartilhado do circuit breaker no PostgreSQL | [SPEC-650](automation/SPEC-650.md) | FR-002 | CT-002 |
| [ADR-152](../adr/ADR-152.md) | ARQ-09.09 · Reserva renovável para tarefas longas | [SPEC-650](automation/SPEC-650.md) | FR-003 | CT-003 |
| [ADR-153](../adr/ADR-153.md) | ARQ-09.10 · Pontos de retomada validados para tarefas interrompidas | [SPEC-650](automation/SPEC-650.md) | FR-004 | CT-004 |
| [ADR-154](../adr/ADR-154.md) | ARQ-09.11 · Cancelamento de tarefas com confirmação da parada local | [SPEC-650](automation/SPEC-650.md) | FR-005 | CT-005 |
| [ADR-155](../adr/ADR-155.md) | ARQ-09.12 · Reaproveitamento de resultados de leitura após cancelamento | [SPEC-650](automation/SPEC-650.md) | FR-006 | CT-006 |
| [ADR-156](../adr/ADR-156.md) | ARQ-09.13 · Aumento gradual de prioridade por tempo de espera elegível | [SPEC-656](automation/SPEC-656.md) | FR-001 | CT-001 |
| [ADR-157](../adr/ADR-157.md) | ARQ-09.14 · Capacidade compartilhada entre filas com limites de concorrência | [SPEC-656](automation/SPEC-656.md) | FR-002 | CT-002 |
| [ADR-158](../adr/ADR-158.md) | ARQ-09.15 · Estimativa de recursos por tipo e porte da etapa | [SPEC-656](automation/SPEC-656.md) | FR-003 | CT-003 |
| [ADR-159](../adr/ADR-159.md) | ARQ-09.16 · Lotes adaptativos para etapas divisíveis | [SPEC-656](automation/SPEC-656.md) | FR-004 | CT-004 |
| [ADR-160](../adr/ADR-160.md) | ARQ-09.17 · Isolamento de falhas por unidade em lotes divisíveis | [SPEC-656](automation/SPEC-656.md) | FR-005 | CT-005 |
| [ADR-161](../adr/ADR-161.md) | ARQ-09.18 · Pendência de revisão humana vinculada à tarefa | [SPEC-656](automation/SPEC-656.md) | FR-006 | CT-006 |
| [ADR-162](../adr/ADR-162.md) | ARQ-09.19 · Liberação após revisão humana por evento e reconciliação periódica | [SPEC-662](automation/SPEC-662.md) | FR-001 | CT-001 |
| [ADR-163](../adr/ADR-163.md) | ARQ-09.20 · Recuperação de agendamentos perdidos por finalidade | [SPEC-662](automation/SPEC-662.md) | FR-002 | CT-002 |
| [ADR-164](../adr/ADR-164.md) | ARQ-09.21 · Sobreposição de execuções agendadas por rotina e escopo | [SPEC-662](automation/SPEC-662.md) | FR-003 | CT-003 |
| [ADR-165](../adr/ADR-165.md) | ARQ-09.22 · Registro atômico da ocorrência agendada e do vínculo com a tarefa | [SPEC-662](automation/SPEC-662.md) | FR-004 | CT-004 |
| [ADR-166](../adr/ADR-166.md) | ARQ-09.23 · Vigência explícita das alterações de horário de rotinas agendadas | [SPEC-662](automation/SPEC-662.md) | FR-005 | CT-005 |
| [ADR-167](../adr/ADR-167.md) | ARQ-09.24 · Retomada configurável após pausa administrativa de uma rotina | [SPEC-662](automation/SPEC-662.md) | FR-006 | CT-006 |
| [ADR-168](../adr/ADR-168.md) | ARQ-09.25 · Fila administrativa de revisão para tarefas com tentativas esgotadas | [SPEC-668](automation/SPEC-668.md) | FR-001 | CT-001 |
| [ADR-169](../adr/ADR-169.md) | ARQ-09.26 · Reprocessamento seletivo após revisão administrativa | [SPEC-668](automation/SPEC-668.md) | FR-002 | CT-002 |
| [ADR-170](../adr/ADR-170.md) | ARQ-09.27 · Reprocessamento administrativo em lote com escopo explícito | [SPEC-668](automation/SPEC-668.md) | FR-003 | CT-003 |
| [ADR-171](../adr/ADR-171.md) | ARQ-09.28 · Monitoramento das filas por estado e motivo da espera | [SPEC-668](automation/SPEC-668.md) | FR-004 | CT-004 |
| [ADR-172](../adr/ADR-172.md) | ARQ-09.29 · Alertas de espera prolongada nas filas | [SPEC-668](automation/SPEC-668.md) | FR-005 | CT-005 |
| [ADR-173](../adr/ADR-173.md) | ARQ-09.30 · Falhas na coleta dos indicadores de fila | [SPEC-668](automation/SPEC-668.md) | FR-006 | CT-006 |
| [ADR-174](../adr/ADR-174.md) | ARQ-10.01 · Visibilidade de recursos em workspaces compartilhados | [SPEC-674](identity/SPEC-674.md) | FR-001 | CT-001 |
| [ADR-175](../adr/ADR-175.md) | ARQ-10.02 · Privacidade por padrão na criação e importação de recursos | [SPEC-674](identity/SPEC-674.md) | FR-002 | CT-002 |
| [ADR-176](../adr/ADR-176.md) | ARQ-10.03 · Delegação do compartilhamento por recurso | [SPEC-674](identity/SPEC-674.md) | FR-003 | CT-003 |
| [ADR-177](../adr/ADR-177.md) | ARQ-10.04 · Encerramento de delegações por perda de permissão | [SPEC-674](identity/SPEC-674.md) | FR-004 | CT-004 |
| [ADR-178](../adr/ADR-178.md) | ARQ-10.05 · Titularidade explícita de recursos criados por rotinas automáticas | [SPEC-678](identity/SPEC-678.md) | FR-001 | CT-001 |
| [ADR-179](../adr/ADR-179.md) | ARQ-10.06 · Renovação da aceitação por mudança de escopo da rotina | [SPEC-678](identity/SPEC-678.md) | FR-002 | CT-002 |
| [ADR-180](../adr/ADR-180.md) | ARQ-10.07 · Continuidade da rotina durante a espera por nova aceitação | [SPEC-678](identity/SPEC-678.md) | FR-003 | CT-003 |
| [ADR-181](../adr/ADR-181.md) | ARQ-10.08 · Substituição de proposta pendente em uma única operação | [SPEC-678](identity/SPEC-678.md) | FR-004 | CT-004 |
| [ADR-182](../adr/ADR-182.md) | ARQ-10.09 · Nova seleção de membros após retorno ao workspace | [SPEC-678](identity/SPEC-678.md) | FR-005 | CT-005 |
| [ADR-183](../adr/ADR-183.md) | ARQ-10.10 · Revalidação da consulta após suspensão temporária | [SPEC-678](identity/SPEC-678.md) | FR-006 | CT-006 |
| [ADR-184](../adr/ADR-184.md) | ARQ-10.11 · Transferência voluntária de projeto com aceite do destinatário | [SPEC-684](planning/SPEC-684.md) | FR-001 | CT-001 |
| [ADR-185](../adr/ADR-185.md) | ARQ-10.12 · Consulta a projetos com titularidade pendente | [SPEC-684](planning/SPEC-684.md) | FR-002 | CT-002 |
| [ADR-186](../adr/ADR-186.md) | ARQ-10.13 · Regularização da titularidade de projeto com aprovação de outro participante | [SPEC-684](planning/SPEC-684.md) | FR-003 | CT-003 |
| [ADR-187](../adr/ADR-187.md) | ARQ-10.14 · Indicação prévia de sucessor para projeto sem outro aprovador | [SPEC-684](planning/SPEC-684.md) | FR-004 | CT-004 |
| [ADR-188](../adr/ADR-188.md) | ARQ-10.15 · Permissão individual para editar o planejamento de um projeto | [SPEC-684](planning/SPEC-684.md) | FR-005 | CT-005 |
| [ADR-189](../adr/ADR-189.md) | ARQ-10.16 · Confirmação individual dos editores pelo novo titular | [SPEC-684](planning/SPEC-684.md) | FR-006 | CT-006 |
| [ADR-190](../adr/ADR-190.md) | ARQ-10.17 · Autenticação multifator por tipo de acesso e ação | [SPEC-690](deferred/SPEC-690.md) | FR-001 | CT-001 |
| [ADR-191](../adr/ADR-191.md) | ARQ-10.18 · Ações sensíveis que exigem autenticação multifator | [SPEC-690](deferred/SPEC-690.md) | FR-002 | CT-002 |
| [ADR-192](../adr/ADR-192.md) | ARQ-10.19 · MFA como melhoria futura e aproveitamento limitado da verificação | [SPEC-690](deferred/SPEC-690.md) | FR-003 | CT-003 |
| [ADR-193](../adr/ADR-193.md) | ARQ-10.20 · Gestão individual e conjunta das sessões ativas | [SPEC-693](identity/SPEC-693.md) | FR-001 | CT-001 |
| [ADR-194](../adr/ADR-194.md) | ARQ-10.21 · Interrupção dos fluxos de uma sessão encerrada | [SPEC-693](identity/SPEC-693.md) | FR-002 | CT-002 |
| [ADR-195](../adr/ADR-195.md) | ARQ-10.22 · Encerramento das sessões após recuperação de senha | [SPEC-693](identity/SPEC-693.md) | FR-003 | CT-003 |
| [ADR-196](../adr/ADR-196.md) | ARQ-10.23 · Nova sessão após troca voluntária de senha | [SPEC-693](identity/SPEC-693.md) | FR-004 | CT-004 |
| [ADR-197](../adr/ADR-197.md) | ARQ-10.24 · Avisos privados após alteração ou recuperação de senha | [SPEC-693](identity/SPEC-693.md) | FR-005 | CT-005 |
| [ADR-198](../adr/ADR-198.md) | ARQ-10.25 · Confirmação da troca nos dois endereços de e-mail | [SPEC-693](identity/SPEC-693.md) | FR-006 | CT-006 |
| [ADR-199](../adr/ADR-199.md) | ARQ-10.26 · Código de recuperação para substituir a confirmação do e-mail anterior | [SPEC-693](identity/SPEC-693.md) | FR-007 | CT-007 |
| [ADR-200](../adr/ADR-200.md) | ARQ-10.27 · E-mail alternativo pré-verificado para recuperação de acesso | [SPEC-693](identity/SPEC-693.md) | FR-008 | CT-008 |
| [ADR-201](../adr/ADR-201.md) | ARQ-10.28 · Substituição e remoção do e-mail alternativo | [SPEC-693](identity/SPEC-693.md) | FR-009 | CT-009 |
| [ADR-202](../adr/ADR-202.md) | ARQ-10.29 · Exportação integral ou seletiva por workspace | [SPEC-702](identity/SPEC-702.md) | FR-001 | CT-001 |
| [ADR-203](../adr/ADR-203.md) | ARQ-10.30 · Autorização específica para exportar recursos de terceiros | [SPEC-702](identity/SPEC-702.md) | FR-002 | CT-002 |
| [ADR-204](../adr/ADR-204.md) | ARQ-10.31 · Permissões separadas para exportar recursos próprios e de terceiros | [SPEC-702](identity/SPEC-702.md) | FR-003 | CT-003 |
| [ADR-205](../adr/ADR-205.md) | ARQ-10.32 · Revisão da exportação após revogação de acesso | [SPEC-702](identity/SPEC-702.md) | FR-004 | CT-004 |
| [ADR-206](../adr/ADR-206.md) | ARQ-10.33 · Exportação de dados estruturados em CSV e JSON | [SPEC-702](identity/SPEC-702.md) | FR-005 | CT-005 |
| [ADR-207](../adr/ADR-207.md) | ARQ-10.34 · Pacote ZIP com índice e inventário de exportação | [SPEC-702](identity/SPEC-702.md) | FR-006 | CT-006 |
| [ADR-208](../adr/ADR-208.md) | ARQ-10.35 · Entrega da exportação no aplicativo com aviso por e-mail | [SPEC-702](identity/SPEC-702.md) | FR-007 | CT-007 |
| [ADR-209](../adr/ADR-209.md) | ARQ-10.36 · Disponibilidade do ZIP por 24 horas e exclusão automática | [SPEC-702](identity/SPEC-702.md) | FR-008 | CT-008 |
| [ADR-210](../adr/ADR-210.md) | ARQ-10.37 · Tolerância para download em andamento no vencimento do ZIP | [SPEC-702](identity/SPEC-702.md) | FR-009 | CT-009 |
| [ADR-211](../adr/ADR-211.md) | ARQ-10.38 · Desativação e exclusão independentes de workspaces | [SPEC-711](identity/SPEC-711.md) | FR-001 | CT-001 |
| [ADR-212](../adr/ADR-212.md) | ARQ-10.39 · Delegação para desativar e reativar workspaces compartilhados | [SPEC-711](identity/SPEC-711.md) | FR-002 | CT-002 |
| [ADR-213](../adr/ADR-213.md) | ARQ-10.40 · Retomada de automações após revisão | [SPEC-711](identity/SPEC-711.md) | FR-003 | CT-003 |
| [ADR-214](../adr/ADR-214.md) | ARQ-10.41 · Exclusão de workspace compartilhado exclusiva do proprietário | [SPEC-711](identity/SPEC-711.md) | FR-004 | CT-004 |
| [ADR-215](../adr/ADR-215.md) | ARQ-10.42 · Verificação da exclusão por domínio e etapa | [SPEC-711](identity/SPEC-711.md) | FR-005 | CT-005 |
| [ADR-216](../adr/ADR-216.md) | ARQ-10.43 · Retenção por categoria e finalidade após exclusão | [SPEC-711](identity/SPEC-711.md) | FR-006 | CT-006 |
| [ADR-217](../adr/ADR-217.md) | ARQ-10.44 · Verificação automática de exclusões ao restaurar backups | [SPEC-711](identity/SPEC-711.md) | FR-007 | CT-007 |
| [ADR-218](../adr/ADR-218.md) | ARQ-10.45 · Retenção do registro de exclusões vinculada às cópias recuperáveis | [SPEC-711](identity/SPEC-711.md) | FR-008 | CT-008 |
| [ADR-219](../adr/ADR-219.md) | ARQ-10.46 · Exclusão guiada da conta do proprietário de workspaces compartilhados | [SPEC-719](identity/SPEC-719.md) | FR-001 | CT-001 |
| [ADR-220](../adr/ADR-220.md) | ARQ-10.47 · Cancelamento de transferências pendentes vinculadas à exclusão da conta | [SPEC-719](identity/SPEC-719.md) | FR-002 | CT-002 |
| [ADR-221](../adr/ADR-221.md) | ARQ-10.48 · Confirmação final da exclusão da conta | [SPEC-719](identity/SPEC-719.md) | FR-003 | CT-003 |
| [ADR-222](../adr/ADR-222.md) | ARQ-10.49 · Vencimento do pedido de exclusão da conta na confirmação final | [SPEC-719](identity/SPEC-719.md) | FR-004 | CT-004 |
| [ADR-223](../adr/ADR-223.md) | ARQ-10.50 · Sete dias para confirmar a exclusão da conta | [SPEC-719](identity/SPEC-719.md) | FR-005 | CT-005 |
| [ADR-224](../adr/ADR-224.md) | ARQ-10.51 · Revisão de feedback pelo administrador geral responsável pelo caso | [SPEC-724](administration/SPEC-724.md) | FR-001 | CT-001 |
| [ADR-225](../adr/ADR-225.md) | ARQ-10.52 · Revogação do compartilhamento de feedback sem retirar o voto | [SPEC-724](administration/SPEC-724.md) | FR-002 | CT-002 |
| [ADR-226](../adr/ADR-226.md) | ARQ-10.53 · Eliminação da cópia de feedback após revogação | [SPEC-724](administration/SPEC-724.md) | FR-003 | CT-003 |
| [ADR-227](../adr/ADR-227.md) | ARQ-10.54 · Limite de retenção da cópia de feedback | [SPEC-724](administration/SPEC-724.md) | FR-004 | CT-004 |
| [ADR-228](../adr/ADR-228.md) | ARQ-10.55 · Contexto mínimo para explicar a próxima etapa da configuração inicial | [SPEC-728](intelligence/SPEC-728.md) | FR-001 | CT-001 |
| [ADR-229](../adr/ADR-229.md) | ARQ-10.56 · Explicação de variações de gastos sem enviar valores à IA externa | [SPEC-728](intelligence/SPEC-728.md) | FR-002 | CT-002 |
| [ADR-230](../adr/ADR-230.md) | ARQ-10.57 · Explicação de totais parciais da carteira por motivo | [SPEC-728](intelligence/SPEC-728.md) | FR-003 | CT-003 |
| [ADR-231](../adr/ADR-231.md) | ARQ-10.58 · Geração de resumos documentais sem ferramentas | [SPEC-728](intelligence/SPEC-728.md) | FR-004 | CT-004 |
| [ADR-232](../adr/ADR-232.md) | ARQ-10.59 · Aviso de instrução indevida identificada em documento | [SPEC-728](intelligence/SPEC-728.md) | FR-005 | CT-005 |
| [ADR-233](../adr/ADR-233.md) | ARQ-10.60 · Sinalização de possível engano no aviso documental | [SPEC-728](intelligence/SPEC-728.md) | FR-006 | CT-006 |
| [ADR-234](../adr/ADR-234.md) | ARQ-10.61 · Feedback exclusivo do administrador geral e canais de atendimento separados | [SPEC-734](administration/SPEC-734.md) | FR-001 | CT-001 |
| [ADR-235](../adr/ADR-235.md) | ARQ-10.62 · Central de Ajuda e Sugestões integrada | [SPEC-734](administration/SPEC-734.md) | FR-002 | CT-002 |
| [ADR-236](../adr/ADR-236.md) | ARQ-11.01 · Biblioteca interna de componentes React compartilhados | [SPEC-736](clients/SPEC-736.md) | FR-001 | CT-001 |
| [ADR-237](../adr/ADR-237.md) | ARQ-11.02 · Tailwind CSS e shadcn/ui na biblioteca compartilhada | [SPEC-736](clients/SPEC-736.md) | FR-002 | CT-002 |
| [ADR-238](../adr/ADR-238.md) | ARQ-11.03 · Modos Claro, Escuro e Sistema no desktop e no portal administrativo | [SPEC-736](clients/SPEC-736.md) | FR-003 | CT-003 |
| [ADR-239](../adr/ADR-239.md) | ARQ-11.04 · Sincronização da aparência por usuário e aplicativo | [SPEC-736](clients/SPEC-736.md) | FR-004 | CT-004 |
| [ADR-240](../adr/ADR-240.md) | ARQ-11.05 · Cores por finalidade no desktop e no portal administrativo | [SPEC-736](clients/SPEC-736.md) | FR-005 | CT-005 |
| [ADR-241](../adr/ADR-241.md) | ARQ-11.06 · Gráfico integrado de fluxo de caixa realizado e projetado | [SPEC-741](clients/SPEC-741.md) | FR-001 | CT-001 |
| [ADR-242](../adr/ADR-242.md) | ARQ-11.07 · Comparação opcional de cenários no fluxo de caixa | [SPEC-741](clients/SPEC-741.md) | FR-002 | CT-002 |
| [ADR-243](../adr/ADR-243.md) | ARQ-11.08 · Destaque e resumo de déficits projetados por cenário | [SPEC-741](clients/SPEC-741.md) | FR-003 | CT-003 |
| [ADR-244](../adr/ADR-244.md) | ARQ-11.09 · Painel lateral de composição do saldo projetado | [SPEC-741](clients/SPEC-741.md) | FR-004 | CT-004 |
| [ADR-245](../adr/ADR-245.md) | ARQ-11.10 · Barra lateral esquerda recolhível no desktop | [SPEC-745](clients/SPEC-745.md) | FR-001 | CT-001 |
| [ADR-246](../adr/ADR-246.md) | ARQ-11.11 · Navegação do desktop organizada por tarefa | [SPEC-745](clients/SPEC-745.md) | FR-002 | CT-002 |
| [ADR-247](../adr/ADR-247.md) | ARQ-11.12 · Expansão independente dos grupos da barra lateral | [SPEC-745](clients/SPEC-745.md) | FR-003 | CT-003 |
| [ADR-248](../adr/ADR-248.md) | ARQ-11.13 · Preferências locais da barra lateral por usuário e workspace | [SPEC-745](clients/SPEC-745.md) | FR-004 | CT-004 |
| [ADR-249](../adr/ADR-249.md) | ARQ-11.14 · Continuidade da seção autorizada ao trocar de workspace | [SPEC-745](clients/SPEC-745.md) | FR-005 | CT-005 |
| [ADR-250](../adr/ADR-250.md) | ARQ-11.15 · Alterações não salvas ao trocar de workspace | [SPEC-745](clients/SPEC-745.md) | FR-006 | CT-006 |
| [ADR-251](../adr/ADR-251.md) | ARQ-11.16 · Verificação automática de salvamento após reconexão | [SPEC-751](clients/SPEC-751.md) | FR-001 | CT-001 |
| [ADR-252](../adr/ADR-252.md) | ARQ-11.17 · Verificação de salvamentos pendentes ao reabrir o desktop | [SPEC-751](clients/SPEC-751.md) | FR-002 | CT-002 |
| [ADR-253](../adr/ADR-253.md) | ARQ-11.18 · Remoção de referências pendentes ao sair da conta | [SPEC-751](clients/SPEC-751.md) | FR-003 | CT-003 |
| [ADR-254](../adr/ADR-254.md) | ARQ-11.19 · Referências pendentes quando a sessão expira por tempo | [SPEC-751](clients/SPEC-751.md) | FR-004 | CT-004 |
| [ADR-255](../adr/ADR-255.md) | ARQ-11.20 · Remoção de referências após encerramento remoto da sessão | [SPEC-751](clients/SPEC-751.md) | FR-005 | CT-005 |
| [ADR-256](../adr/ADR-256.md) | ARQ-11.21 · Remoção seletiva de referências após revogação de acesso | [SPEC-751](clients/SPEC-751.md) | FR-006 | CT-006 |
| [ADR-257](../adr/ADR-257.md) | ARQ-11.22 · Escolha explícita após perda de acesso ao workspace ativo | [SPEC-751](clients/SPEC-751.md) | FR-007 | CT-007 |
| [ADR-258](../adr/ADR-258.md) | ARQ-11.23 · Retorno à lista autorizada após perda de acesso ao recurso aberto | [SPEC-751](clients/SPEC-751.md) | FR-008 | CT-008 |
| [ADR-259](../adr/ADR-259.md) | ARQ-11.24 · Atualização automática da tela de consulta após reconexão | [SPEC-759](clients/SPEC-759.md) | FR-001 | CT-001 |
| [ADR-260](../adr/ADR-260.md) | ARQ-11.25 · Preservação em memória de formulário ainda não enviado | [SPEC-759](clients/SPEC-759.md) | FR-002 | CT-002 |
| [ADR-261](../adr/ADR-261.md) | ARQ-11.26 · Comparação de edições concorrentes após reconexão | [SPEC-759](clients/SPEC-759.md) | FR-003 | CT-003 |
| [ADR-262](../adr/ADR-262.md) | ARQ-11.27 · Comparação de três valores em conflitos no mesmo campo | [SPEC-759](clients/SPEC-759.md) | FR-004 | CT-004 |
| [ADR-263](../adr/ADR-263.md) | ARQ-11.28 · Escolha explícita por campo conflitante | [SPEC-759](clients/SPEC-759.md) | FR-005 | CT-005 |
| [ADR-264](../adr/ADR-264.md) | ARQ-11.29 · Preservação de escolhas válidas ao renovar a comparação | [SPEC-759](clients/SPEC-759.md) | FR-006 | CT-006 |
| [ADR-265](../adr/ADR-265.md) | ARQ-11.30 · Ocultação de valores nas consultas do desktop | [SPEC-765](clients/SPEC-765.md) | FR-001 | CT-001 |
| [ADR-266](../adr/ADR-266.md) | ARQ-11.31 · Valores ocultos a cada abertura do desktop | [SPEC-765](clients/SPEC-765.md) | FR-002 | CT-002 |
| [ADR-267](../adr/ADR-267.md) | ARQ-11.32 · Valores ocultos a cada troca de workspace | [SPEC-765](clients/SPEC-765.md) | FR-003 | CT-003 |
| [ADR-268](../adr/ADR-268.md) | ARQ-11.33 · Exibição de valores restrita ao formulário financeiro | [SPEC-765](clients/SPEC-765.md) | FR-004 | CT-004 |
| [ADR-269](../adr/ADR-269.md) | ARQ-11.34 · Ocultação individual de descrições e observações | [SPEC-765](clients/SPEC-765.md) | FR-005 | CT-005 |
| [ADR-270](../adr/ADR-270.md) | ARQ-11.35 · Privacidade na lista de anexos de lançamentos | [SPEC-765](clients/SPEC-765.md) | FR-006 | CT-006 |
| [ADR-271](../adr/ADR-271.md) | ARQ-11.36 · Confirmação por abertura de documento original | [SPEC-771](clients/SPEC-771.md) | FR-001 | CT-001 |
| [ADR-272](../adr/ADR-272.md) | ARQ-11.37 · Confirmação de exportação com privacidade ativa | [SPEC-771](clients/SPEC-771.md) | FR-002 | CT-002 |
| [ADR-273](../adr/ADR-273.md) | ARQ-11.38 · Lembrete de privacidade junto ao download do ZIP | [SPEC-771](clients/SPEC-771.md) | FR-003 | CT-003 |
| [ADR-274](../adr/ADR-274.md) | ARQ-11.39 · Exibição individual de mensagens do assistente financeiro | [SPEC-771](clients/SPEC-771.md) | FR-004 | CT-004 |
| [ADR-275](../adr/ADR-275.md) | ARQ-11.40 · Revisão de proposta financeira com privacidade ativa | [SPEC-771](clients/SPEC-771.md) | FR-005 | CT-005 |
| [ADR-276](../adr/ADR-276.md) | ARQ-11.41 · Privacidade dos alertas financeiros dentro do desktop | [SPEC-771](clients/SPEC-771.md) | FR-006 | CT-006 |
| [ADR-277](../adr/ADR-277.md) | ARQ-11.42 · Notificações financeiras nativas opcionais no desktop | [SPEC-771](clients/SPEC-771.md) | FR-007 | CT-007 |
| [ADR-278](../adr/ADR-278.md) | ARQ-11.43 · Execução opcional em segundo plano ao fechar a janela | [SPEC-771](clients/SPEC-771.md) | FR-008 | CT-008 |
| [ADR-279](../adr/ADR-279.md) | ARQ-11.44 · Privacidade ao reabrir a janela pela bandeja ou barra de menus | [SPEC-771](clients/SPEC-771.md) | FR-009 | CT-009 |
| [ADR-280](../adr/ADR-280.md) | ARQ-11.45 · Privacidade ao restaurar uma janela minimizada | [SPEC-771](clients/SPEC-771.md) | FR-010 | CT-010 |
| [ADR-281](../adr/ADR-281.md) | ARQ-11.46 · Internacionalização do desktop e do portal administrativo | [SPEC-781](clients/SPEC-781.md) | FR-001 | CT-001 |
| [ADR-282](../adr/ADR-282.md) | ARQ-11.47 · Formato regional selecionável na V1.0 | [SPEC-781](clients/SPEC-781.md) | FR-002 | CT-002 |
| [ADR-283](../adr/ADR-283.md) | ARQ-11.48 · Escolha explícita para números com separadores ambíguos | [SPEC-781](clients/SPEC-781.md) | FR-003 | CT-003 |
| [ADR-284](../adr/ADR-284.md) | ARQ-11.49 · Escolha explícita para datas ambíguas digitadas ou coladas | [SPEC-781](clients/SPEC-781.md) | FR-004 | CT-004 |
| [ADR-285](../adr/ADR-285.md) | ARQ-11.50 · Formatos regionais por coluna na importação de CSV e XLSX | [SPEC-785](clients/SPEC-785.md) | FR-001 | CT-001 |
| [ADR-286](../adr/ADR-286.md) | ARQ-11.51 · Reutilização de formatos regionais nos modelos de importação | [SPEC-785](clients/SPEC-785.md) | FR-002 | CT-002 |
| [ADR-287](../adr/ADR-287.md) | ARQ-11.52 · Correções locais e novas versões de modelos de importação | [SPEC-785](clients/SPEC-785.md) | FR-003 | CT-003 |
| [ADR-288](../adr/ADR-288.md) | ARQ-11.53 · Sugestão de versão compatível na importação manual | [SPEC-785](clients/SPEC-785.md) | FR-004 | CT-004 |
| [ADR-289](../adr/ADR-289.md) | ARQ-11.54 · Importação manual parcial com confirmação explícita | [SPEC-785](clients/SPEC-785.md) | FR-005 | CT-005 |
| [ADR-290](../adr/ADR-290.md) | ARQ-11.55 · Correção de linhas pendentes no aplicativo ou por reenvio | [SPEC-785](clients/SPEC-785.md) | FR-006 | CT-006 |
| [ADR-291](../adr/ADR-291.md) | ARQ-11.56 · Lote independente para linhas novas no reenvio | [SPEC-785](clients/SPEC-785.md) | FR-007 | CT-007 |
| [ADR-292](../adr/ADR-292.md) | ARQ-11.57 · Comparação de divergências em lançamentos já efetivados | [SPEC-785](clients/SPEC-785.md) | FR-008 | CT-008 |
| [ADR-293](../adr/ADR-293.md) | ARQ-11.58 · Reutilização da decisão de manter o registro atual | [SPEC-785](clients/SPEC-785.md) | FR-009 | CT-009 |
| [ADR-294](../adr/ADR-294.md) | ARQ-11.59 · Verificação automática e manual de atualizações do desktop | [SPEC-785](clients/SPEC-785.md) | FR-010 | CT-010 |
| [ADR-295](../adr/ADR-295.md) | ARQ-11.60 · Download manual ou automático de atualizações do desktop | [SPEC-795](clients/SPEC-795.md) | FR-001 | CT-001 |
| [ADR-296](../adr/ADR-296.md) | ARQ-11.61 · Instalação de atualizações opcionais do desktop | [SPEC-795](clients/SPEC-795.md) | FR-002 | CT-002 |
| [ADR-297](../adr/ADR-297.md) | ARQ-11.62 · Revisão guiada de pendências antes da instalação no desktop | [SPEC-795](clients/SPEC-795.md) | FR-003 | CT-003 |
| [ADR-298](../adr/ADR-298.md) | ARQ-11.63 · Atualizações obrigatórias do desktop conforme o risco | [SPEC-795](clients/SPEC-795.md) | FR-004 | CT-004 |
| [ADR-299](../adr/ADR-299.md) | ARQ-11.64 · Recuperação assistida de falhas de atualização do desktop | [SPEC-795](clients/SPEC-795.md) | FR-005 | CT-005 |
| [ADR-300](../adr/ADR-300.md) | ARQ-11.65 · Sugestão de instalador do desktop com escolha manual | [SPEC-795](clients/SPEC-795.md) | FR-006 | CT-006 |
| [ADR-301](../adr/ADR-301.md) | ARQ-11.66 · Sistemas e arquiteturas do desktop na V1.0 | [SPEC-795](clients/SPEC-795.md) | FR-007 | CT-007 |
| [ADR-302](../adr/ADR-302.md) | ARQ-11.67 · Matriz de compatibilidade do desktop por lançamento | [SPEC-802](clients/SPEC-802.md) | FR-001 | CT-001 |
| [ADR-303](../adr/ADR-303.md) | ARQ-11.68 · Avisos por etapas de fim de suporte no desktop | [SPEC-802](clients/SPEC-802.md) | FR-002 | CT-002 |
| [ADR-304](../adr/ADR-304.md) | ARQ-11.69 · Distribuição gradual de atualizações opcionais do desktop | [SPEC-802](clients/SPEC-802.md) | FR-003 | CT-003 |
| [ADR-305](../adr/ADR-305.md) | ARQ-11.70 · Confirmação da liberação antes de instalar atualizações do desktop | [SPEC-802](clients/SPEC-802.md) | FR-004 | CT-004 |
| [ADR-306](../adr/ADR-306.md) | ARQ-11.71 · Aviso sobre versão retirada já instalada no desktop | [SPEC-802](clients/SPEC-802.md) | FR-005 | CT-005 |
| [ADR-307](../adr/ADR-307.md) | ARQ-11.72 · Rascunho de suporte a partir do aviso de versão retirada | [SPEC-802](clients/SPEC-802.md) | FR-006 | CT-006 |
| [ADR-308](../adr/ADR-308.md) | ARQ-11.73 · Indicador de respostas do suporte não lidas no desktop | [SPEC-802](clients/SPEC-802.md) | FR-007 | CT-007 |
| [ADR-309](../adr/ADR-309.md) | ARQ-11.74 · Notificações nativas opcionais de respostas do suporte | [SPEC-809](clients/SPEC-809.md) | FR-001 | CT-001 |
| [ADR-310](../adr/ADR-310.md) | ARQ-11.75 · Acompanhamento de sugestões de melhoria pelo autor | [SPEC-809](clients/SPEC-809.md) | FR-002 | CT-002 |
| [ADR-311](../adr/ADR-311.md) | ARQ-11.76 · Agrupamento manual de sugestões semelhantes | [SPEC-809](clients/SPEC-809.md) | FR-003 | CT-003 |
| [ADR-312](../adr/ADR-312.md) | ARQ-11.77 · Assistência da IA na triagem de sugestões | [SPEC-809](clients/SPEC-809.md) | FR-004 | CT-004 |
| [ADR-313](../adr/ADR-313.md) | ARQ-11.78 · Atualização em lote da situação das sugestões | [SPEC-809](clients/SPEC-809.md) | FR-005 | CT-005 |
| [ADR-314](../adr/ADR-314.md) | ARQ-11.79 · Mensagens em lote com entrega privada por sugestão | [SPEC-809](clients/SPEC-809.md) | FR-006 | CT-006 |
| [ADR-315](../adr/ADR-315.md) | ARQ-11.80 · Indicadores de novidades nas sugestões | [SPEC-809](clients/SPEC-809.md) | FR-007 | CT-007 |
| [ADR-316](../adr/ADR-316.md) | ARQ-11.81 · Notificações nativas opcionais sobre sugestões de melhoria | [SPEC-809](clients/SPEC-809.md) | FR-008 | CT-008 |
| [ADR-317](../adr/ADR-317.md) | ARQ-11.82 · Agrupamento de notificações nativas por solicitação | [SPEC-809](clients/SPEC-809.md) | FR-009 | CT-009 |
| [ADR-318](../adr/ADR-318.md) | ARQ-11.83 · Horários de silêncio a cargo do sistema operacional | [SPEC-809](clients/SPEC-809.md) | FR-010 | CT-010 |
| [ADR-319](../adr/ADR-319.md) | ARQ-11.84 · Busca e filtros em Minhas solicitações | [SPEC-819](clients/SPEC-819.md) | FR-001 | CT-001 |
| [ADR-320](../adr/ADR-320.md) | ARQ-11.85 · Data de referência do filtro de período em Minhas solicitações | [SPEC-819](clients/SPEC-819.md) | FR-002 | CT-002 |
| [ADR-321](../adr/ADR-321.md) | ARQ-11.86 · Carregamento progressivo em Minhas solicitações | [SPEC-819](clients/SPEC-819.md) | FR-003 | CT-003 |
| [ADR-322](../adr/ADR-322.md) | ARQ-11.87 · Novidades durante a consulta de solicitações | [SPEC-819](clients/SPEC-819.md) | FR-004 | CT-004 |
| [ADR-323](../adr/ADR-323.md) | ARQ-11.88 · Painel lateral expansível para detalhes de solicitações | [SPEC-819](clients/SPEC-819.md) | FR-005 | CT-005 |
| [ADR-324](../adr/ADR-324.md) | ARQ-11.89 · Rascunhos temporários de respostas em chamados de suporte | [SPEC-819](clients/SPEC-819.md) | FR-006 | CT-006 |
| [ADR-325](../adr/ADR-325.md) | ARQ-11.90 · Confirmação de envio de respostas após falha de conexão | [SPEC-819](clients/SPEC-819.md) | FR-007 | CT-007 |
| [ADR-326](../adr/ADR-326.md) | ARQ-11.91 · Seis situações dos chamados de suporte | [SPEC-826](administration/SPEC-826.md) | FR-001 | CT-001 |
| [ADR-327](../adr/ADR-327.md) | ARQ-11.92 · Encerramento de chamados resolvidos por confirmação ou prazo | [SPEC-826](administration/SPEC-826.md) | FR-002 | CT-002 |
| [ADR-328](../adr/ADR-328.md) | ARQ-11.93 · Prazo e lembrete para encerramento de chamados resolvidos | [SPEC-826](administration/SPEC-826.md) | FR-003 | CT-003 |
| [ADR-329](../adr/ADR-329.md) | ARQ-11.94 · Reabertura de chamados encerrados | [SPEC-826](administration/SPEC-826.md) | FR-004 | CT-004 |
| [ADR-330](../adr/ADR-330.md) | ARQ-11.95 · Navegação bidirecional entre chamados vinculados | [SPEC-826](administration/SPEC-826.md) | FR-005 | CT-005 |
| [ADR-331](../adr/ADR-331.md) | ARQ-11.96 · Categoria opcional na abertura de chamados de suporte | [SPEC-826](administration/SPEC-826.md) | FR-006 | CT-006 |
| [ADR-332](../adr/ADR-332.md) | ARQ-11.97 · Impacto informado pelo autor na triagem de chamados | [SPEC-826](administration/SPEC-826.md) | FR-007 | CT-007 |
| [ADR-333](../adr/ADR-333.md) | ARQ-11.98 · Quatro níveis de prioridade dos chamados de suporte | [SPEC-826](administration/SPEC-826.md) | FR-008 | CT-008 |
| [ADR-334](../adr/ADR-334.md) | ARQ-11.99 · Escalonamento automático de chamados críticos | [SPEC-826](administration/SPEC-826.md) | FR-009 | CT-009 |
| [ADR-335](../adr/ADR-335.md) | ARQ-11.100 · Tempo de espera e prioridade sem metas de primeira resposta | [SPEC-826](administration/SPEC-826.md) | FR-010 | CT-010 |
| [ADR-336](../adr/ADR-336.md) | ARQ-11.101 · Atendimento assumido voluntariamente na fila de suporte | [SPEC-836](administration/SPEC-836.md) | FR-001 | CT-001 |
| [ADR-337](../adr/ADR-337.md) | ARQ-11.102 · Retorno automático à fila após revogação de acesso do atendente | [SPEC-836](administration/SPEC-836.md) | FR-002 | CT-002 |
| [ADR-338](../adr/ADR-338.md) | ARQ-11.103 · Devolução individual ou em lote dos próprios chamados | [SPEC-836](administration/SPEC-836.md) | FR-003 | CT-003 |
| [ADR-339](../adr/ADR-339.md) | ARQ-11.104 · Notas internas nos chamados de suporte | [SPEC-836](administration/SPEC-836.md) | FR-004 | CT-004 |
| [ADR-340](../adr/ADR-340.md) | ARQ-11.105 · Correções vinculadas a notas internas de suporte | [SPEC-836](administration/SPEC-836.md) | FR-005 | CT-005 |
| [ADR-341](../adr/ADR-341.md) | ARQ-11.106 · Remoção de conteúdo sensível em notas internas de suporte | [SPEC-836](administration/SPEC-836.md) | FR-006 | CT-006 |
| [ADR-342](../adr/ADR-342.md) | ARQ-11.107 · Delegação por chamado da revisão de notas sensíveis | [SPEC-836](administration/SPEC-836.md) | FR-007 | CT-007 |
| [ADR-343](../adr/ADR-343.md) | ARQ-11.108 · Sinalização de conteúdo sensível por atendentes | [SPEC-836](administration/SPEC-836.md) | FR-008 | CT-008 |
| [ADR-344](../adr/ADR-344.md) | ARQ-11.109 · Liberação de notas após sinalização improcedente | [SPEC-836](administration/SPEC-836.md) | FR-009 | CT-009 |
| [ADR-345](../adr/ADR-345.md) | ARQ-11.110 · Atendimento direto pelo administrador geral na V1.0 | [SPEC-836](administration/SPEC-836.md) | FR-010 | CT-010 |
| [ADR-346](../adr/ADR-346.md) | ARQ-11.111 · Menu lateral compacto do portal administrativo | [SPEC-846](clients/SPEC-846.md) | FR-001 | CT-001 |
| [ADR-347](../adr/ADR-347.md) | ARQ-11.112 · Painel administrativo de pendências com acesso direto | [SPEC-846](clients/SPEC-846.md) | FR-002 | CT-002 |
| [ADR-348](../adr/ADR-348.md) | ARQ-11.113 · Atualização das pendências ao entrar e voltar ao painel | [SPEC-846](clients/SPEC-846.md) | FR-003 | CT-003 |
| [ADR-349](../adr/ADR-349.md) | ARQ-11.114 · Falhas parciais por indicador no painel administrativo | [SPEC-846](clients/SPEC-846.md) | FR-004 | CT-004 |
| [ADR-350](../adr/ADR-350.md) | ARQ-11.115 · Validação de acessibilidade por componente e fluxo essencial | [SPEC-850](clients/SPEC-850.md) | FR-001 | CT-001 |
| [ADR-351](../adr/ADR-351.md) | ARQ-11.116 · Reorganização da interface ao ampliar ou redimensionar a janela | [SPEC-850](clients/SPEC-850.md) | FR-002 | CT-002 |
| [ADR-352](../adr/ADR-352.md) | ARQ-11.117 · Controles de zoom pelo menu Exibir e pelo teclado | [SPEC-850](clients/SPEC-850.md) | FR-003 | CT-003 |
| [ADR-353](../adr/ADR-353.md) | ARQ-11.118 · Preferência local de zoom por usuário e dispositivo | [SPEC-850](clients/SPEC-850.md) | FR-004 | CT-004 |
| [ADR-354](../adr/ADR-354.md) | ARQ-11.119 · Escolha da tecnologia no planejamento da versão móvel | [SPEC-854](deferred/SPEC-854.md) | FR-001 | CT-001 |
| [ADR-355](../adr/ADR-355.md) | ARQ-11.120 · Separação entre estado da interface e dados do servidor | [SPEC-855](clients/SPEC-855.md) | FR-001 | CT-001 |
| [ADR-356](../adr/ADR-356.md) | ARQ-11.121 · TanStack Query no desktop e no portal administrativo | [SPEC-855](clients/SPEC-855.md) | FR-002 | CT-002 |
| [ADR-357](../adr/ADR-357.md) | ARQ-11.122 · React para estado local e Zustand para estado visual compartilhado | [SPEC-855](clients/SPEC-855.md) | FR-003 | CT-003 |
| [ADR-358](../adr/ADR-358.md) | ARQ-11.123 · Recharts para gráficos financeiros | [SPEC-855](clients/SPEC-855.md) | FR-004 | CT-004 |
| [ADR-359](../adr/ADR-359.md) | ARQ-11.124 · Visão resumida de séries extensas no fluxo de caixa | [SPEC-859](clients/SPEC-859.md) | FR-001 | CT-001 |
| [ADR-360](../adr/ADR-360.md) | ARQ-11.125 · Seleção de intervalo por datas ou arraste no gráfico de fluxo de caixa | [SPEC-859](clients/SPEC-859.md) | FR-002 | CT-002 |
| [ADR-361](../adr/ADR-361.md) | ARQ-11.126 · Aplicação explícita do intervalo ampliado ao dashboard | [SPEC-859](clients/SPEC-859.md) | FR-003 | CT-003 |
| [ADR-362](../adr/ADR-362.md) | ARQ-11.127 · Desfazer a última alteração de período pelo gráfico | [SPEC-859](clients/SPEC-859.md) | FR-004 | CT-004 |
| [ADR-363](../adr/ADR-363.md) | ARQ-11.128 · Atalhos de período no dashboard financeiro | [SPEC-859](clients/SPEC-859.md) | FR-005 | CT-005 |
| [ADR-364](../adr/ADR-364.md) | ARQ-11.129 · Período inicial do dashboard por usuário e workspace | [SPEC-859](clients/SPEC-859.md) | FR-006 | CT-006 |
| [ADR-365](../adr/ADR-365.md) | ARQ-11.130 · Sincronização do período inicial do dashboard entre dispositivos | [SPEC-859](clients/SPEC-859.md) | FR-007 | CT-007 |
| [ADR-366](../adr/ADR-366.md) | ARQ-11.131 · Visibilidade e ordem dos indicadores do dashboard | [SPEC-866](clients/SPEC-866.md) | FR-001 | CT-001 |
| [ADR-367](../adr/ADR-367.md) | ARQ-11.132 · Sincronização da disposição dos indicadores entre dispositivos | [SPEC-866](clients/SPEC-866.md) | FR-002 | CT-002 |
| [ADR-368](../adr/ADR-368.md) | ARQ-11.133 · Novos indicadores opcionais em dashboards personalizados | [SPEC-866](clients/SPEC-866.md) | FR-003 | CT-003 |
| [ADR-369](../adr/ADR-369.md) | ARQ-11.134 · Retirada do selo “Novo” por indicador do dashboard | [SPEC-866](clients/SPEC-866.md) | FR-004 | CT-004 |
| [ADR-370](../adr/ADR-370.md) | ARQ-11.135 · Sincronização das marcações de novidades entre dispositivos | [SPEC-866](clients/SPEC-866.md) | FR-005 | CT-005 |
| [ADR-371](../adr/ADR-371.md) | ARQ-11.136 · Retomada da configuração inicial pelo dashboard | [SPEC-871](clients/SPEC-871.md) | FR-001 | CT-001 |
| [ADR-372](../adr/ADR-372.md) | ARQ-11.137 · Dispensa do lembrete de configuração entre sessões e dispositivos | [SPEC-871](clients/SPEC-871.md) | FR-002 | CT-002 |
| [ADR-373](../adr/ADR-373.md) | ARQ-11.138 · Resumo do progresso ao retomar a configuração inicial | [SPEC-871](clients/SPEC-871.md) | FR-003 | CT-003 |
| [ADR-374](../adr/ADR-374.md) | ARQ-11.139 · Etapas opcionais puladas na configuração inicial | [SPEC-871](clients/SPEC-871.md) | FR-004 | CT-004 |
| [ADR-375](../adr/ADR-375.md) | ARQ-11.140 · Acesso às etapas opcionais após concluir a configuração | [SPEC-871](clients/SPEC-871.md) | FR-005 | CT-005 |
| [ADR-376](../adr/ADR-376.md) | ARQ-11.141 · Escolha entre retomar o rascunho e começar do zero | [SPEC-876](clients/SPEC-876.md) | FR-001 | CT-001 |
| [ADR-377](../adr/ADR-377.md) | ARQ-11.142 · Substituição confirmada do rascunho de etapa opcional | [SPEC-876](clients/SPEC-876.md) | FR-002 | CT-002 |
| [ADR-378](../adr/ADR-378.md) | ARQ-11.143 · Descarte manual de rascunho de etapa opcional | [SPEC-876](clients/SPEC-876.md) | FR-003 | CT-003 |
| [ADR-379](../adr/ADR-379.md) | ARQ-11.144 · Data e hora do último salvamento do rascunho | [SPEC-876](clients/SPEC-876.md) | FR-004 | CT-004 |
| [ADR-380](../adr/ADR-380.md) | ARQ-11.145 · Fuso de exibição do último salvamento do rascunho | [SPEC-876](clients/SPEC-876.md) | FR-005 | CT-005 |
| [ADR-381](../adr/ADR-381.md) | ARQ-11.146 · Revisão final da configuração inicial por situação | [SPEC-881](clients/SPEC-881.md) | FR-001 | CT-001 |
| [ADR-382](../adr/ADR-382.md) | ARQ-11.147 · Edição de propostas na etapa de origem | [SPEC-881](clients/SPEC-881.md) | FR-002 | CT-002 |
| [ADR-383](../adr/ADR-383.md) | ARQ-11.148 · Comparação das propostas após uma correção | [SPEC-881](clients/SPEC-881.md) | FR-003 | CT-003 |
| [ADR-384](../adr/ADR-384.md) | ARQ-11.149 · Comparação com a versão imediatamente anterior | [SPEC-881](clients/SPEC-881.md) | FR-004 | CT-004 |
| [ADR-385](../adr/ADR-385.md) | ARQ-11.150 · Resumo de conclusão da configuração inicial | [SPEC-881](clients/SPEC-881.md) | FR-005 | CT-005 |
| [ADR-386](../adr/ADR-386.md) | ARQ-12.01 · Uma EC2 com Docker Compose e metas de recuperação | [SPEC-886](operations/SPEC-886.md) | FR-001 | CT-001 |
| [ADR-387](../adr/ADR-387.md) | ARQ-12.02 · Publicação controlada pelo GitHub Actions | [SPEC-886](operations/SPEC-886.md) | FR-002 | CT-002 |
| [ADR-388](../adr/ADR-388.md) | ARQ-12.03 · Controle de custos e expansão autorizada | [SPEC-886](operations/SPEC-886.md) | FR-003 | CT-003 |

## Lacunas abertas · 15

| Fonte | Tema | SPEC | Requisito | Cenário |
|---|---|---|---|---|
| [L01](../architecture/GAPS.md) | Funcionamento sem IA externa | [SPEC-061](acceptance/SPEC-061.md) | FR-001 | CT-001 |
| [L02](../architecture/GAPS.md) | Governança dos recursos computacionais | [SPEC-062](acceptance/SPEC-062.md) | FR-001 | CT-001 |
| [L03](../architecture/GAPS.md) | Permissões por recurso individual | [SPEC-063](acceptance/SPEC-063.md) | FR-001 | CT-001 |
| [L04](../architecture/GAPS.md) | Versionamento de configurações críticas | [SPEC-064](acceptance/SPEC-064.md) | FR-001 | CT-001 |
| [L05](../architecture/GAPS.md) | Proteção contra instruções maliciosas contidas nos documentos processados pela IA | [SPEC-065](acceptance/SPEC-065.md) | FR-001 | CT-001 |
| [L06](../architecture/GAPS.md) | Políticas de privacidade por funcionalidade de IA | [SPEC-066](acceptance/SPEC-066.md) | FR-001 | CT-001 |
| [L07](../architecture/GAPS.md) | Fusos horários e localização | [SPEC-067](acceptance/SPEC-067.md) | FR-001 | CT-001 |
| [L08](../architecture/GAPS.md) | Internacionalização | [SPEC-068](acceptance/SPEC-068.md) | FR-001 | CT-001 |
| [L09](../architecture/GAPS.md) | Exportação e portabilidade dos dados dos usuários | [SPEC-069](acceptance/SPEC-069.md) | FR-001 | CT-001 |
| [L10](../architecture/GAPS.md) | Distribuição e atualização do aplicativo Electron | [SPEC-070](acceptance/SPEC-070.md) | FR-001 | CT-001 |
| [L11](../architecture/GAPS.md) | Controle de versão dos modelos de IA | [SPEC-071](acceptance/SPEC-071.md) | FR-001 | CT-001 |
| [L12](../architecture/GAPS.md) | Indisponibilidade de dependências externas | [SPEC-072](acceptance/SPEC-072.md) | FR-001 | CT-001 |
| [L13](../architecture/GAPS.md) | Testes de carga | [SPEC-073](acceptance/SPEC-073.md) | FR-001 | CT-001 |
| [L14](../architecture/GAPS.md) | Exclusão e desativação coordenada de workspaces | [SPEC-074](acceptance/SPEC-074.md) | FR-001 | CT-001 |
| [L15](../architecture/GAPS.md) | Orçamento operacional de infraestrutura e IA | [SPEC-075](acceptance/SPEC-075.md) | FR-001 | CT-001 |
