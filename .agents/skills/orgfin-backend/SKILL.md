---
name: orgfin-backend
description: Desenvolver casos de uso e bootstrap do monólito modular Python.
---

# orgfin-backend

Comece pela [referência da tarefa](../../../docs/architecture/ARQ-02-backend.md) e aplique as [regras do projeto](../../../AGENTS.md).

Mantenha transporte fino, dependências explícitas e coordenação no caso de uso. Atravesse domínios só pelas interfaces públicas. Delimite Unit of Work e trate falha antes e depois do commit.

Exercite o caminho sem LLM, erro de permissão e encerramento dos recursos. Para workers revalide o acesso na execução.
