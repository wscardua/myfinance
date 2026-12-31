# UX-35 — Cadastro de recorrências já existentes

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre o histórico

Ao cadastrar uma [receita ou despesa recorrente](../features/FEATURE-07.md) que já aparece no extrato, como aproveitar os lançamentos registrados antes da primeira previsão?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Começar na próxima ocorrência | Criar a série a partir da data escolhida. Manter o histórico anterior separado. | Simplifica o cadastro. Uma despesa variável pode exigir estimativas manuais por mais tempo. |
| B · Oferecer vínculo com o histórico | Permitir selecionar e confirmar lançamentos anteriores da mesma série. Manter disponível a criação sem vínculos. | Pode aproveitar o histórico na primeira estimativa. Uma associação errada pode distorcer previsões futuras. |

**Recomendação para validação · opção B.** Mostrar correspondências possíveis sem seleção automática. Antes de salvar, exibir as datas, valores e o impacto dos vínculos na previsão. Não gerar pagamentos, recebimentos ou pendências retroativas a partir de lacunas no histórico.

## Fluxo proposto

- Informar a primeira ocorrência a prever, a frequência, o término opcional, a moeda e a regra de valor. Mostrar as próximas datas segundo a [RN-01.01](../business-rules/01-nucleo-financeiro.md), incluindo ajustes de fim de semana e meses curtos.
- Oferecer seleção manual de operações anteriores autorizadas. Conferir tipo, moeda, período e posição original. Não associar um lançamento a mais de uma ocorrência nem usar coincidência de valor como confirmação. Excluir vínculos incompatíveis e exigir revisão de ambiguidades.
- Para despesas variáveis com estimativa histórica, aplicar a [RN-02.02](../business-rules/02-planejamento.md) apenas às três últimas ocorrências comparáveis, autorizadas e integralmente liquidadas. Se faltarem dados, solicitar estimativa manual. Manter a escolha de valor manual por série.
- Revalidar permissões e versões na confirmação. Não alterar valores, datas, liquidações ou períodos fechados. Preservar a identidade das ocorrências conforme o [ADR-026](../adr/ADR-026.md). Repetir a mesma intenção não duplica a série. Permitir corrigir um vínculo sem apagar o lançamento original.
- A [PB-27](../contracts/27-recorrencias.md) e a [UX-10](10-recorrencias.md) continuam regendo alterações futuras, pausas e encerramento.

## Exemplo fictício

O usuário cadastra a conta de energia para abril e confirma três contas já pagas de R$ 120, R$ 150 e R$ 180. A média para abril é R$ 150. A vinculação não movimenta o caixa novamente. Se apenas duas contas forem elegíveis, solicitar uma estimativa manual.
