# ARQ-05 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 36 questões** · v1.3 · 30/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [arquitetura do motor financeiro](ARQ-05-financial.md) reúne as 29 questões originais e sete da [FEATURE 32](../features/FEATURE-32.md). As subdivisões de 05.06 e 05.17 explicam os 43 registros de decisão.

| Questão | Decisões aprovadas |
|---|---|
| ARQ-05.01 | [ADR-013 — Partidas dobradas internas](../adr/ADR-013.md) |
| ARQ-05.02 | [ADR-014 — Ledger lógico unificado por workspace](../adr/ADR-014.md) |
| ARQ-05.03 | [ADR-015 — Operação, lançamento e partida](../adr/ADR-015.md) |
| ARQ-05.04 | [ADR-016 — Ledger como fonte oficial dos saldos](../adr/ADR-016.md) |
| ARQ-05.05 | [ADR-017 — Materialização síncrona dos saldos atuais](../adr/ADR-017.md) |
| ARQ-05.06 | [ADR-018 — Saldos históricos sob demanda](../adr/ADR-018.md) · [ADR-019 — Rastreabilidade temporal dos saldos](../adr/ADR-019.md) |
| ARQ-05.07 | [ADR-020 — Competência e caixa no mesmo ledger](../adr/ADR-020.md) |
| ARQ-05.08 | [ADR-021 — Data de efeito explícita por lançamento](../adr/ADR-021.md) |
| ARQ-05.09 | [ADR-022 — Estados financeiros por responsabilidade](../adr/ADR-022.md) |
| ARQ-05.10 | [ADR-023 — Operações retroativas e atualização seletiva](../adr/ADR-023.md) |
| ARQ-05.11 | [ADR-024 — Correções, estornos e reversões vinculadas](../adr/ADR-024.md) |
| ARQ-05.12 | [ADR-025 — Conciliação por alocação de valores](../adr/ADR-025.md) |
| ARQ-05.13 | [ADR-026 — Recorrências com janela móvel e projeção complementar](../adr/ADR-026.md) |
| ARQ-05.14 | [ADR-027 — Materialização completa dos parcelamentos conhecidos](../adr/ADR-027.md) |
| ARQ-05.15 | [ADR-028 — Contas de crédito, cartões, limites e faturas](../adr/ADR-028.md) |
| ARQ-05.16 | [ADR-029 — Liquidações independentes e alocações N:M](../adr/ADR-029.md) |
| ARQ-05.17 | [ADR-030 — Balanceamento independente por moeda](../adr/ADR-030.md) · [ADR-031 — Gestão cambial global e por workspace](../adr/ADR-031.md) · [ADR-032 — Conversões vinculadas às alocações](../adr/ADR-032.md) · [ADR-033 — Indicadores cambiais derivados](../adr/ADR-033.md) · [ADR-034 — Custo médio ponderado móvel](../adr/ADR-034.md) · [ADR-035 — Consolidação multimoedas por indicador](../adr/ADR-035.md) · [ADR-036 — Histórico de cotações e contingência cambial](../adr/ADR-036.md) |
| ARQ-05.18 | [ADR-037 — Precisão monetária e arredondamento](../adr/ADR-037.md) |
| ARQ-05.19 | [ADR-038 — Componentes financeiros e agrupamento contábil](../adr/ADR-038.md) |
| ARQ-05.20 | [ADR-039 — Transferências próprias com trânsito seletivo](../adr/ADR-039.md) |
| ARQ-05.21 | [ADR-040 — Reservas virtuais por conta e moeda](../adr/ADR-040.md) |
| ARQ-05.22 | [ADR-041 — Saldo livre por horizonte configurável](../adr/ADR-041.md) |
| ARQ-05.23 | [ADR-042 — Fechamento opcional de períodos por conta](../adr/ADR-042.md) |
| ARQ-05.24 | [ADR-043 — Exclusão conforme a natureza e o estado do registro](../adr/ADR-043.md) |
| ARQ-05.25 | [ADR-044 — Idempotência e controle híbrido de concorrência](../adr/ADR-044.md) |
| ARQ-05.26 | [ADR-045 — Vínculos por valor entre planos e fatos financeiros](../adr/ADR-045.md) |
| ARQ-05.27 | [ADR-046 — Propostas de IA com prévia versionada e confirmação](../adr/ADR-046.md) |
| ARQ-05.28 | [ADR-047 — Integração futura de financiamentos e investimentos](../adr/ADR-047.md) |
| ARQ-05.29 | [ADR-048 — Datas civis e fusos financeiros por contexto](../adr/ADR-048.md) |
| ARQ-05.30 | [ADR-049 — Catálogo de criptoativos compartilhado no workspace](../adr/ADR-049.md) |
| ARQ-05.31 | [ADR-050 — Carteiras por local de guarda com múltiplos ativos e redes](../adr/ADR-050.md) |
| ARQ-05.32 | [ADR-051 — Escala decimal por criptoativo](../adr/ADR-051.md) |
| ARQ-05.33 | [ADR-052 — Compras, vendas e trocas de criptoativos como operações compostas](../adr/ADR-052.md) |
| ARQ-05.34 | [ADR-053 — Transferências de criptoativos com taxas discriminadas](../adr/ADR-053.md) |
| ARQ-05.35 | [ADR-054 — Cotações manuais multimoedas para criptoativos](../adr/ADR-054.md) · coleta automática incluída posteriormente pelo [ADR-087](../adr/ADR-087.md) |
| ARQ-05.36 | [ADR-055 — Partidas auxiliares de quantidade e consolidação patrimonial](../adr/ADR-055.md) |

## Pontos de controle para a especificação

- **Reconstrução e concorrência.** Comparar saldos e posições reconstruídos com os valores materializados após estorno, operação retroativa e confirmação repetida. Verificar a correspondência econômica além do balanceamento.
- **Consolidação.** Conferir transferências parciais, taxas em outro ativo, reservas vinculadas, preços ausentes e acesso revogado. Manter trânsito e posições sem dupla contagem e sinalizar subtotais incompletos.
- **Independência da IA.** Verificar cálculos e operações manuais com o provedor indisponível. Exigir nova confirmação se mudar o impacto de uma proposta.
- **Escopo e pendências.** As [questões funcionais 1 e 4](../features/PENDING.md), abertas no encerramento da ARQ-05, foram aprovadas em 29/12/2026. Permanecem as [15 lacunas transversais](GAPS.md), inclusive L07. Investimentos gerais, financiamentos especializados e relatórios inteligentes avançados seguem adiados.

Esta revisão é documental. Os cenários acima ainda exigem testes no produto. O proprietário aprovou o conjunto em 26/12/2026 e autorizou o avanço para a [ARQ-06](ARQ-06-ai.md).
