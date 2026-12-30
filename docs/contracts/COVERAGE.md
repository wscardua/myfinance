# Etapa 8 — Cobertura preliminar dos contratos

**Revisão em andamento** · v1.11 · 30/12/2026 · [Índice da etapa](INDEX.md)

A revisão relaciona as 32 funcionalidades do [catálogo](../features/INDEX.md) aos contratos disponíveis. São 29 na V1.0 e três adiadas. Uma referência indica cobertura parcial ou regra compartilhada. A lista não certifica que todas as operações estejam especificadas. PB-01 a PB-32 estão aprovadas. A [PB-33](33-reservas.md) trata da insuficiência de cobertura de reservas por conta e moeda.

| Funcionalidades | Base existente | Detalhamento restante |
|---|---|---|
| 01 e 27 · Dashboard e saúde financeira | PB-10, PB-13, PB-22 e MD-17 | Consulta de histórico e detalhes das dimensões da nota. |
| 02, 05 e 06 · Contas, categorias e fornecedores | PB-02, PB-03, PB-06, PB-23, PB-24, PB-25, PB-26 e PB-29 | Conferir os contratos de criação e consulta dos cadastros e a cobertura das reservas (PB-33). |
| 03, 04, 07, 08, 09 e 29 · Movimentos, recorrências, compromissos, cartões e moedas | PB-06, PB-08, PB-09, PB-12, PB-25, PB-27, PB-28, PB-29, PB-30 e PB-31 | Criação, suspensão e encerramento de séries, recebimentos parciais e devoluções em trânsito, registro de compras parceladas completas e manutenção de cotações manuais. |
| 12, 13, 14, 15 e 16 · Planejamento | PB-12, PB-13, PB-23, PB-30, PB-32, MD-11 e MD-12 | Reservas (PB-33), orçamentos, metas, projetos, permissões e versões de simulações salvas. |
| 17, 18, 19 e 28 · Importação, conciliação, comprovantes e documentos | PB-07, PB-08, PB-14, PB-15, PB-28, PB-29 e PB-30 | Revisões de campos do OCR, origem das evidências, reprocessamento e histórico documental. |
| 20, 21, 22, 23 e 26 · Assistente e personalização | PB-16, PB-17, PB-18, PB-21 e PB-26 | Confirmação de outras propostas selecionadas, memórias, padrões e exclusões do aprendizado. |
| 24 · Alertas | PB-19 e PB-31 | Preferências, condições de disparo e controle de leitura por canal. |
| 30 e 31 · Identidade e administração | PB-04, PB-05, PB-17 a PB-21 e PB-31 | Ciclo da conta, acesso aos recursos, configurações versionadas, cotas e auditoria. |
| 32 · Criptoativos | PB-10, PB-11, PB-23, PB-25 e PB-31 | Cadastro de carteiras e ativos, saldos iniciais e mapeamento de cotações. |
| 10, 11 e 25 · Adiadas | Fora da V1.0 | Preservar o adiamento de dívidas e financiamentos, investimentos e relatórios avançados. |

Consolidar os detalhes por domínio conforme os [critérios da etapa](INDEX.md) e o [modelo físico](../data-model/INDEX.md). Levar ao proprietário apenas mudanças de escopo, autorização, risco, custos, disponibilidade ou contratos relevantes. A validação documental não substitui a futura verificação Protobuf com Buf e os testes entre clientes e servidor.
