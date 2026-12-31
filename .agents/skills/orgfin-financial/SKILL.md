---
name: orgfin-financial
description: Revisar lançamentos, saldos, idempotência, precisão e efeitos no motor Financial.
---

# orgfin-financial

Comece pela [referência da tarefa](../../../docs/architecture/ARQ-05-financial.md) e aplique as [regras do projeto](../../../AGENTS.md).

Mapeie fato, data, moeda e partidas por operação. Separe realizado, previsão e simulação. Preserve valores liquidados. Confira autorização atual e intenção em reenvios e recuperação.

Reconstrua o saldo pelo livro com dados sintéticos. Teste arredondamento, moeda divergente, repetição e falha parcial sem duplicar efeitos.
