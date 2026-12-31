# Etapa 9 — Experiência do usuário e design system

**UX-01 a UX-28 aprovadas · UX-29 em análise** · v1.28 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [revisão aprovada da etapa 8](../contracts/REVIEW.md) vinculou o detalhamento dos contratos e do modelo físico aos fluxos de uso. A [ARQ-11](../architecture/ARQ-11-clients.md) já define as decisões de arquitetura dos clientes. Esta etapa especifica o comportamento e a apresentação. O desenvolvimento permanece na etapa 11.

## Base aprovada

- Desktop para o usuário e portal web para a administração. Compartilhar [componentes React](../adr/ADR-236.md) e [fundamentos visuais](../adr/ADR-237.md). Cada cliente mantém sua navegação e suas permissões. Aplicativo móvel permanece futuro.
- Preservar [Claro, Escuro e Sistema](../adr/ADR-238.md), [cores por finalidade](../adr/ADR-240.md), [navegação por tarefa](../adr/ADR-246.md) e [menu administrativo](../adr/ADR-346.md). As escolhas de aparência e as preferências de privacidade têm escopos próprios.
- Conferir [teclado e leitor de tela](../adr/ADR-350.md), [redimensionamento e zoom](../adr/ADR-351.md), perda de acesso e reconexão. Aplicar as [REV-03 a REV-05 e REV-08](../architecture/REVIEW.md) também aos dados derivados.
- Manter o [atendimento direto pelo administrador geral](../adr/ADR-345.md), o [feedback exclusivo da IA](../adr/ADR-234.md) e os canais de suporte e sugestões separados.

## Sequência proposta de trabalho

| Grupo | Funcionalidades do [catálogo](../features/INDEX.md) | Trabalho previsto |
|---|---|---|
| Ações frequentes e componentes compartilhados | 03 e 31 | [UX-01 aprovada](01-area-de-trabalho.md) para despesa manual e resposta a chamado. [UX-02 aprovada](02-densidade.md) para listas e formulários. [UX-19 aprovada](19-suporte.md) para a lista de chamados. [UX-20 aprovada](20-feedback-ia.md) para feedback da IA. [UX-24 aprovada](24-privacidade-feedback.md) para limites de divulgação. [UX-25 aprovada](25-paleta.md) para a paleta dos dois clientes. [UX-29 em análise](29-auditoria.md) para retenção da auditoria. Completar depois receitas, suporte, sugestões, consulta de auditoria e gestão de configurações. |
| Acesso e orientação | 01, 24, 27 e 30 | [UX-03 aprovada](03-dashboard.md) para o dashboard. [UX-04 aprovada](04-objetivos.md) para a configuração inicial. [UX-21 aprovada](21-alertas.md) para alertas e resumos. [UX-22 aprovada](22-saude-financeira.md) para saúde financeira. [UX-23 aprovada](23-acesso.md) para compartilhamento. [UX-27 aprovada](27-exclusao-espacos.md) para exclusão de espaços. [UX-28 aprovada](28-recuperacao.md) para a recuperação de dados. Completar entrada e gestão de espaços. |
| Contas e movimentações | 02, 04, 05, 06, 07, 08, 09, 29 e 32 | [UX-05 aprovada](05-saldo-inicial.md) para a primeira conta. [UX-08 aprovada](08-diferenca.md) para diferenças em pagamentos e recebimentos. [UX-09 aprovada](09-fatura.md) para faturas revisadas. [UX-10 aprovada](10-recorrencias.md) para pausa e encerramento de séries. [UX-14 aprovada](14-criptoativos.md) para criptoativos. [UX-15 aprovada](15-transferencia-cripto.md) para transferências entre carteiras. [UX-26 aprovada](26-consultas-cotacoes.md) para a conferência de cotações de câmbio e criptoativos no portal. Cadastros, transferências, compromissos, faturas, moedas e carteiras. |
| Planejamento | 12, 13, 14, 15 e 16 | [UX-11 aprovada](11-simulacao.md) para simulação de compras. [UX-12 aprovada](12-orcamento.md) para replanejamento. [UX-13 aprovada](13-meta-projeto.md) para metas vinculadas. Projeções, reservas, metas, projetos e simulações salvas. |
| Documentos | 17, 18, 19 e 28 | [UX-06 aprovada](06-revisao-importacao.md) para importações com pendências. [UX-07 aprovada](07-conciliacao.md) para pagamentos agrupados. [UX-16 aprovada](16-comprovantes.md) para conferência de comprovantes. Evidências, revisão e histórico por perfil documental. |
| Assistente e personalização | 20, 21, 22, 23 e 26 | [UX-17 aprovada](17-esclarecimentos.md) para lançamentos em linguagem natural. [UX-18 aprovada](18-personalizacao.md) para controles pessoais. Propostas, classificação, análises, memórias, padrões e controles pessoais. |
| Adiadas | 10, 11 e 25 | Preservar fora da V1.0 dívidas e financiamentos, investimentos e relatórios avançados. |

## Critérios para concluir cada fluxo

Vincular estados de tela, campos, ações e recuperação aos métodos, validações e registros persistidos. Distinguir proposta visual, regra aprovada, exemplo e pendência. Registrar no [mapa de cobertura](../contracts/COVERAGE.md) a evidência por operação, incluindo as lacunas. Antes de encerrar a etapa, verificar as 29 funcionalidades da V1.0 e os oito domínios. Agrupar as decisões de impacto para o proprietário. Incorporar diretamente os detalhes reversíveis na especificação.

**Histórico · 30/12/2026.** Etapa aberta após a aprovação da opção B na revisão dos contratos. A UX-01 aprovou o painel lateral adaptável nos dois fluxos de acessibilidade do ADR-350. A UX-02 aprovou o espaçamento por tarefa. A UX-03 aprovou o saldo livre em primeiro lugar na disposição padrão. A UX-04 aprovou a lista de objetivos com ajuda opcional. A UX-05 aprovou a prévia do saldo inicial na mesma tela. A UX-06 aprovou a revisão por motivo principal. A UX-07 trata da conciliação de pagamentos agrupados.

**Histórico · 31/12/2026.** A UX-07 aprovou sugestões de conciliação com revisão explícita. A UX-08 aprovou informar o valor antes de esclarecer diferenças. A UX-09 aprovou destacar alterações da fatura. A UX-10 aprovou a pausa pela ocorrência de retorno. A UX-11 aprovou comparar compras na mesma tela. A UX-12 aprovou o remanejamento entre categorias. A UX-13 aprovou a apresentação conjunta de meta e projeto. A UX-14 aprovou a consulta inicial por ativo. A UX-15 aprovou o registro guiado de transferências. A UX-16 aprovou o trecho junto ao campo em revisão. A UX-17 aprovou esclarecimentos junto à despesa. A UX-18 aprovou o painel de personalização com controles independentes. A UX-19 aprovou o filtro inicial “Minha ação”. A UX-20 trata do painel de feedback da IA.

**Histórico · 31/12/2026.** A UX-20 aprovou a abertura por funcionalidade no painel de feedback da IA. A UX-21 aprovou preferências por espaço e computador. A UX-22 aprovou a composição da nota antes do histórico. A UX-23 aprovou a revisão de acesso por alterações. A UX-24 aprovou o mínimo de 20 participantes distintos por grupo e período fechado. A UX-25 aprovou o azul-marinho nos dois clientes. A UX-26 aprovou teto adicional dentro da cota da fonte e reserva para a coleta diária. A UX-27 aprovou a meta interna de 24 horas para remoção de dados ativos sem retenção aprovada. A UX-28 aprovou a janela de recuperação de 30 dias. A UX-29 trata da retenção por categoria de auditoria.
