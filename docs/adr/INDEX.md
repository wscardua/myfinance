# Registro de decisões arquiteturais

**54 ADRs consolidados** · v1.43 · 26/12/2026 · [Índice](../INDEX.md)

Registros das decisões conceituais aprovadas nas ARQ-01 a ARQ-04 e nas questões ARQ-05.01 a ARQ-05.35, incluindo as duas decisões de avaliação cambial. As alternativas sintetizam a justificativa técnica. Nenhum registro implica benchmark executado.

- [ADR-001 — Client-server online-only](ADR-001.md) · ARQ-01
- [ADR-002 — Monólito modular Python](ADR-002.md) · ARQ-02
- [ADR-003 — Comunicação gRPC e Protobuf](ADR-003.md) · ARQ-03
- [ADR-004 — Multitenancy por workspace](ADR-004.md) · ARQ-04
- [ADR-005 — AWS com infraestrutura enxuta](ADR-005.md) · ARQ-01
- [ADR-006 — RDS PostgreSQL e pgvector](ADR-006.md) · ARQ-04
- [ADR-007 — S3 em produção e emulação local](ADR-007.md) · ARQ-04
- [ADR-008 — Fila persistente PostgreSQL](ADR-008.md) · ARQ-04
- [ADR-009 — Arquitetura orientada a eventos](ADR-009.md) · ARQ-04
- [ADR-010 — Abstração de provedores de IA](ADR-010.md) · ARQ-02
- [ADR-011 — Amazon Bedrock como provedor prioritário](ADR-011.md) · ARQ-01
- [ADR-012 — BAAI/bge-m3 self-hosted](ADR-012.md) · ARQ-01
- [ADR-013 — Partidas dobradas internas](ADR-013.md) · ARQ-05.01
- [ADR-014 — Ledger lógico unificado por workspace](ADR-014.md) · ARQ-05.02
- [ADR-015 — Operação, lançamento e partida](ADR-015.md) · ARQ-05.03
- [ADR-016 — Ledger como fonte oficial dos saldos](ADR-016.md) · ARQ-05.04
- [ADR-017 — Materialização síncrona dos saldos atuais](ADR-017.md) · ARQ-05.05
- [ADR-018 — Saldos históricos sob demanda](ADR-018.md) · ARQ-05.06.1
- [ADR-019 — Rastreabilidade temporal dos saldos](ADR-019.md) · ARQ-05.06.2
- [ADR-020 — Competência e caixa no mesmo ledger](ADR-020.md) · ARQ-05.07
- [ADR-021 — Data de efeito explícita por lançamento](ADR-021.md) · ARQ-05.08
- [ADR-022 — Estados financeiros por responsabilidade](ADR-022.md) · ARQ-05.09
- [ADR-023 — Operações retroativas e atualização seletiva](ADR-023.md) · ARQ-05.10
- [ADR-024 — Correções, estornos e reversões vinculadas](ADR-024.md) · ARQ-05.11
- [ADR-025 — Conciliação por alocação de valores](ADR-025.md) · ARQ-05.12
- [ADR-026 — Recorrências com janela móvel e projeção complementar](ADR-026.md) · ARQ-05.13
- [ADR-027 — Materialização completa dos parcelamentos conhecidos](ADR-027.md) · ARQ-05.14
- [ADR-028 — Contas de crédito, cartões, limites e faturas](ADR-028.md) · ARQ-05.15
- [ADR-029 — Liquidações independentes e alocações N:M](ADR-029.md) · ARQ-05.16
- [ADR-030 — Balanceamento independente por moeda](ADR-030.md) · ARQ-05.17.1
- [ADR-031 — Gestão cambial global e por workspace](ADR-031.md) · ARQ-05.17.2
- [ADR-032 — Conversões vinculadas às alocações](ADR-032.md) · ARQ-05.17.3
- [ADR-033 — Indicadores cambiais derivados](ADR-033.md) · ARQ-05.17.4.1
- [ADR-034 — Custo médio ponderado móvel](ADR-034.md) · ARQ-05.17.4.2
- [ADR-035 — Consolidação multimoedas por indicador](ADR-035.md) · ARQ-05.17.5
- [ADR-036 — Histórico de cotações e contingência cambial](ADR-036.md) · ARQ-05.17.6
- [ADR-037 — Precisão monetária e arredondamento](ADR-037.md) · ARQ-05.18
- [ADR-038 — Componentes financeiros e agrupamento contábil](ADR-038.md) · ARQ-05.19
- [ADR-039 — Transferências próprias com trânsito seletivo](ADR-039.md) · ARQ-05.20
- [ADR-040 — Reservas virtuais por conta e moeda](ADR-040.md) · ARQ-05.21
- [ADR-041 — Saldo livre por horizonte configurável](ADR-041.md) · ARQ-05.22
- [ADR-042 — Fechamento opcional de períodos por conta](ADR-042.md) · ARQ-05.23
- [ADR-043 — Exclusão conforme a natureza e o estado do registro](ADR-043.md) · ARQ-05.24
- [ADR-044 — Idempotência e controle híbrido de concorrência](ADR-044.md) · ARQ-05.25
- [ADR-045 — Vínculos por valor entre planos e fatos financeiros](ADR-045.md) · ARQ-05.26
- [ADR-046 — Propostas de IA com prévia versionada e confirmação](ADR-046.md) · ARQ-05.27
- [ADR-047 — Integração futura de financiamentos e investimentos](ADR-047.md) · ARQ-05.28
- [ADR-048 — Datas civis e fusos financeiros por contexto](ADR-048.md) · ARQ-05.29
- [ADR-049 — Catálogo de criptoativos compartilhado no workspace](ADR-049.md) · ARQ-05.30
- [ADR-050 — Carteiras por local de guarda com múltiplos ativos e redes](ADR-050.md) · ARQ-05.31
- [ADR-051 — Escala decimal por criptoativo](ADR-051.md) · ARQ-05.32
- [ADR-052 — Compras, vendas e trocas de criptoativos como operações compostas](ADR-052.md) · ARQ-05.33
- [ADR-053 — Transferências de criptoativos com taxas discriminadas](ADR-053.md) · ARQ-05.34
- [ADR-054 — Cotações manuais multimoedas para criptoativos](ADR-054.md) · ARQ-05.35
