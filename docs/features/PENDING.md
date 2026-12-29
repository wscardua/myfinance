# FEATURE 02 e FEATURE 29 — Questões para refinamento

**2 pendentes · 2 aprovadas** · v1.3 · 29/12/2026 · [Índice](../INDEX.md)

A [REV-10](../architecture/REVIEW.md) aprova a separação dos escopos de cadastro. A política cambial foi definida na ARQ-05.17.2.

As questões 1 e 4 permanecem em aberto.

1. Uma conta poderá possuir subcontas para organização dos
   recursos, inclusive na mesma moeda?

   Recomendação anterior: sim.

2. Será possível criar reservas virtuais vinculadas às contas,
   sem movimentar o dinheiro na instituição financeira?

   **Sim, aprovada em 26/12/2026.** Reservas virtuais com controle de cobertura conforme o [ADR-040](../adr/ADR-040.md).

3. As taxas cambiais deverão ser atualizadas automaticamente
   e também aceitar informação manual?

   **Sim, aprovada em 26/12/2026.** Coleta automática e entrada manual autorizada conforme o [ADR-031](../adr/ADR-031.md).

4. O catálogo de instituições deverá possuir instituições
   globais e cadastros personalizados pelo usuário?

   Recomendação anterior: sim.

## Proposta para validação conjunta das questões 1 e 4

A [FEATURE 02](FEATURE-02.md) admite várias contas por instituição. A [FEATURE 29](FEATURE-29.md) preserva a moeda de cada conta. As opções abaixo mantêm as reservas virtuais já aprovadas.

| Opção | Subcontas | Instituições |
|---|---|---|
| A · Estrutura simples | Contas independentes, sem agrupamento por conta principal. | Apenas catálogo global mantido pela administração. |
| B · Agrupamento e cadastro privado | Permitir agrupar subcontas com saldo e extrato próprios, inclusive na mesma moeda. | Combinar catálogo global com instituições privadas do workspace, sem publicação automática. |

**Recomendação pendente de aprovação.** Opção B. Tratar a conta principal do grupo como consolidadora, sem saldo independente nem lançamentos diretos. Somar cada subconta autorizada uma única vez e respeitar as regras de conversão na apresentação consolidada. Para separar dinheiro por finalidade dentro de um saldo único, usar as [reservas virtuais](../adr/ADR-040.md). O agrupamento exige evitar duplicidades e impedir que o total revele subcontas sem permissão. O cadastro privado exige distinguir instituições locais e globais.
