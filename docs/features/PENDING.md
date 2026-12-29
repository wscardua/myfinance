# Refinamento funcional — Decisões e pendências

**1 pendente · 4 aprovadas** · v1.4 · 29/12/2026 · [Índice](../INDEX.md)

A [REV-10](../architecture/REVIEW.md) aprova a separação dos escopos de cadastro. A política cambial foi definida na ARQ-05.17.2.

## FEATURE 02 e FEATURE 29 — Contas e moedas

1. Uma conta poderá possuir subcontas para organização dos
   recursos, inclusive na mesma moeda?

   **Opção B aprovada em 29/12/2026.** Subcontas com saldo e extrato próprios, inclusive na mesma moeda. A conta principal apenas consolida.

2. Será possível criar reservas virtuais vinculadas às contas,
   sem movimentar o dinheiro na instituição financeira?

   **Sim, aprovada em 26/12/2026.** Reservas virtuais com controle de cobertura conforme o [ADR-040](../adr/ADR-040.md).

3. As taxas cambiais deverão ser atualizadas automaticamente
   e também aceitar informação manual?

   **Sim, aprovada em 26/12/2026.** Coleta automática e entrada manual autorizada conforme o [ADR-031](../adr/ADR-031.md).

4. O catálogo de instituições deverá possuir instituições
   globais e cadastros personalizados pelo usuário?

   **Opção B aprovada em 29/12/2026.** Permitir instituições globais e privadas do workspace. Cadastrar uma instituição privada não a publica no catálogo global.

### Alternativas avaliadas nas questões 1 e 4

A [FEATURE 02](FEATURE-02.md) admite várias contas por instituição. A [FEATURE 29](FEATURE-29.md) preserva a moeda de cada conta. As opções abaixo mantêm as reservas virtuais já aprovadas.

| Opção | Subcontas | Instituições |
|---|---|---|
| A · Estrutura simples | Contas independentes, sem agrupamento por conta principal. | Apenas catálogo global mantido pela administração. |
| B · Agrupamento e cadastro privado | Permitir agrupar subcontas com saldo e extrato próprios, inclusive na mesma moeda. | Combinar catálogo global com instituições privadas do workspace, sem publicação automática. |

**Decisão aprovada · Opção B para ambas.** Tratar a conta principal do grupo como consolidadora, sem saldo independente nem lançamentos diretos. Somar cada subconta autorizada uma única vez e respeitar as regras de conversão na apresentação consolidada. Para separar dinheiro por finalidade dentro de um saldo único, usar as [reservas virtuais](../adr/ADR-040.md). O agrupamento exige evitar duplicidades e impedir que o total revele subcontas sem permissão. O cadastro privado exige distinguir instituições locais e globais.

### Exemplos de verificação propostos

- Agrupar duas subcontas de R$ 5.000 e R$ 3.000 e outra de US$ 500. Com acesso a todas e todas incluídas, exibir R$ 8.000 e US$ 500 por moeda. Para um total único, aplicar a [conversão por indicador](../adr/ADR-035.md). Uma reserva virtual de R$ 1.000 não aumenta o patrimônio.
- Retirar o acesso à subconta de R$ 3.000. Conferir que o total autorizado em reais passa a R$ 5.000 e que a subconta privada não aparece nos detalhes. Recusar lançamentos diretos na consolidadora.
- Cadastrar uma instituição privada em um workspace. Verificar que ela não aparece na consulta global nem em outro workspace.

## FEATURE 03 e FEATURE 05 — Lançamentos e categorias

5. **Pendente de aprovação.** Exigir [categoria](FEATURE-05.md) para registrar uma [receita ou despesa manual](FEATURE-03.md) quando os demais dados obrigatórios já estiverem válidos?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Exigir categoria | Solicitar a classificação antes de salvar. | Evita itens sem categoria, mas pode atrasar o registro ou induzir uma escolha imprecisa. |
| B · Permitir classificar depois | Sinalizar como “A classificar” e oferecer filtro e reclassificação individual ou em lote. | Agiliza o registro, mas exige destacar valores ainda sem classificação nos relatórios. |

**Recomendação em análise · B.** Preservar a natureza de receita ou despesa e a situação de previsto ou realizado. Incluir o valor uma única vez nos totais correspondentes. Classificar depois não cria outra movimentação nem altera o valor liquidado. Preservar as regras de autorização, histórico e confirmação de propostas da IA.
