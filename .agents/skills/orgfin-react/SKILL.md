---
name: orgfin-react
description: Implementar componentes React e TypeScript compartilhados, estado e formulários dos clientes.
---

# orgfin-react

Comece pela [referência da tarefa](../../../docs/adr/ADR-236.md) e aplique as [regras do projeto](../../../AGENTS.md).

Use ADR-237 e ADR-355. Mantenha apresentação e ações específicas na biblioteca. Separe dados de consulta e rascunho. Evite importar IPC, gRPC ou lógica financeira em componentes comuns.

Verifique ambos os clientes quando houver compartilhamento. Teste troca de espaço, respostas tardias e preservação de foco.
