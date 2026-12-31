# Etapa 8 — Cobertura dos contratos por fluxo

**Acompanhamento na etapa 9** · v1.44 · 31/12/2026 · [Índice da etapa](INDEX.md)

A revisão relaciona as 32 funcionalidades do [catálogo](../features/INDEX.md) aos contratos disponíveis. São 29 na V1.0 e três adiadas. Uma referência indica cobertura parcial ou regra compartilhada. A lista não certifica que todas as operações estejam especificadas. PB-01 a PB-39 estão aprovadas. A [revisão transversal](REVIEW.md) registra a aprovação da opção B. Completar as operações pendentes nos [fluxos da etapa 9](../ux/INDEX.md).

| Funcionalidades | Base existente | Detalhamento restante |
|---|---|---|
| 01 e 27 · Dashboard e saúde financeira | PB-10, PB-13, PB-22 e MD-17 | [UX-03 aprovada](../ux/03-dashboard.md) e [PB-22](22-dashboard.md) detalham ordem, saldo livre, vencimentos e preferências. [UX-22 aprovada](../ux/22-saude-financeira.md) para histórico e dimensões da nota. |
| 02, 05 e 06 · Contas, categorias e fornecedores | PB-02, PB-03, PB-06, PB-23, PB-24, PB-25, PB-26, PB-29 e PB-33 | [UX-05 aprovada](../ux/05-saldo-inicial.md) para o saldo inicial. Conferir os contratos de criação e consulta dos cadastros. |
| 03, 04, 07, 08, 09 e 29 · Movimentos, recorrências, compromissos, cartões e moedas | PB-06, PB-08, PB-09, PB-12, PB-25, PB-27, PB-28, PB-29, PB-30, PB-31, PB-35 e PB-36 | [UX-08 aprovada](../ux/08-diferenca.md) para valores inferiores ao saldo em aberto. [UX-09 aprovada](../ux/09-fatura.md) para faturas revisadas. [UX-10 aprovada](../ux/10-recorrencias.md) para suspensão e encerramento de séries. Criação de séries, devoluções em trânsito, registro de compras parceladas completas e manutenção de cotações manuais. |
| 12, 13, 14, 15 e 16 · Planejamento | PB-12, PB-13, PB-23, PB-30, PB-32, PB-33, MD-11 e MD-12 | [UX-11 aprovada](../ux/11-simulacao.md) para compras à vista e parceladas. [UX-12 aprovada](../ux/12-orcamento.md) para replanejamento por categoria. [UX-13 aprovada](../ux/13-meta-projeto.md) para metas vinculadas. Orçamentos, metas, projetos, permissões e versões de simulações salvas. |
| 17, 18, 19 e 28 · Importação, conciliação, comprovantes e documentos | PB-07, PB-08, PB-14, PB-15, PB-28, PB-29, PB-30 e PB-34 | [UX-06 aprovada](../ux/06-revisao-importacao.md) para revisão das pendências. [UX-07 aprovada](../ux/07-conciliacao.md) para pagamentos agrupados. [UX-16 aprovada](../ux/16-comprovantes.md) para conferir comprovantes. Origem das evidências, reprocessamento e histórico documental. |
| 20, 21, 22, 23 e 26 · Assistente e personalização | PB-16, PB-17, PB-18, PB-21, PB-26, PB-35 e PB-36 | [UX-04 aprovada](../ux/04-objetivos.md) para a escolha de objetivos. [UX-17 aprovada](../ux/17-esclarecimentos.md) para esclarecer propostas. [UX-18 aprovada](../ux/18-personalizacao.md) para controles pessoais. Consulta e revisão de memórias e padrões. |
| 24 · Alertas | PB-19, PB-31 e PB-37 | [UX-21 aprovada](../ux/21-alertas.md) para preferências. Completar condições de disparo. |
| 30 e 31 · Identidade e administração | PB-04, PB-05, PB-17 a PB-21, PB-23, PB-31 e PB-39 | [UX-19 aprovada](../ux/19-suporte.md) para a lista administrativa de suporte. [UX-20 aprovada](../ux/20-feedback-ia.md) para o painel de feedback da IA. [UX-24 aprovada](../ux/24-privacidade-feedback.md) para limites de divulgação antes da habilitação. [UX-23 aprovada](../ux/23-acesso.md) para revisão de acesso aos recursos. Ciclo da conta, consulta de versões e auditoria. |
| 32 · Criptoativos | PB-10, PB-11, PB-23, PB-25, PB-31 e PB-38 | [UX-14 aprovada](../ux/14-criptoativos.md) para consulta de posições. [UX-15 aprovada](../ux/15-transferencia-cripto.md) para transferências. Cadastro de carteiras e ativos e mapeamento de cotações. |
| 10, 11 e 25 · Adiadas | Fora da V1.0 | Preservar o adiamento de dívidas e financiamentos, investimentos e relatórios avançados. |

A [UX-01 aprovada](../ux/01-area-de-trabalho.md) detalha a despesa manual (03) na [PB-06](06-operacoes.md) e a resposta administrativa (31) na [PB-20](20-solicitacoes.md). Os demais fluxos dessas funcionalidades continuam pendentes.

A [UX-26 em análise](../ux/26-consultas-cotacoes.md) reúne as funcionalidades 29, 31 e 32. A [PB-31](31-cotacoes.md) já prevê conferência independente. Resta decidir como limitar consultas adicionais e detalhar a configuração e o registro de consumo.

Consolidar os detalhes por domínio conforme os [critérios da etapa](INDEX.md) e o [modelo físico](../data-model/INDEX.md). Levar ao proprietário apenas mudanças de escopo, autorização, risco, custos, disponibilidade ou contratos relevantes. A validação documental não substitui a futura verificação Protobuf com Buf e os testes entre clientes e servidor.
