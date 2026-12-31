---
name: orgfin-memory
description: Retomar sessões, reconciliar estado e publicar checkpoints locais do desenvolvimento.
---

# orgfin-memory

Comece pela [referência da tarefa](../../../docs/harness/SDD.md) e aplique as [regras do projeto](../../../AGENTS.md).

Use resume global e depois resume no escopo. Compare a última ação com a SPEC, o diff e o relatório, inclusive testes ignorados. Em divergência investigue o log antes de repetir trabalho.

Grave somente fatos sanitizados por checkpoint com o predecessor lido. Em conflito releia e incorpore o avanço alheio. Nunca reescreva o histórico para ocultar uma falha.
