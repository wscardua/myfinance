---
name: orgfin-electron
description: Trabalhar no desktop Electron, fronteiras main, preload, renderer e ciclo de vida nativo.
---

# orgfin-electron

Comece pela [referência da tarefa](../../../docs/architecture/ARQ-11-clients.md) e aplique as [regras do projeto](../../../AGENTS.md).

Prefira gRPC no processo principal. Exponha no preload operações estreitas via IPC isolado. Valide origem e parâmetros. Evite pontes genéricas. Siga as decisões de sessão, recuperação e privacidade.

Teste chamada indevida, reconexão sem reenvio duplicado, revogação e restauração da janela. Para distribuição confira L10 e ARQ-12.
