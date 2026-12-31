---
name: orgfin-database
description: Modelar PostgreSQL, SQLAlchemy, Alembic e isolamento por workspace.
---

# orgfin-database

Comece pela [referência da tarefa](../../../docs/architecture/ARQ-04-data.md) e aplique as [regras do projeto](../../../AGENTS.md).

Cruze MD-01 a MD-03 com a MD específica. Proteja vínculos entre espaços e recursos restritos. Separe papel de migração e de execução. Para dinheiro confira MD-06.

Teste migração vazia e atualização aplicável. Reutilize a conexão entre dois espaços sintéticos com o papel real da aplicação e confira leitura e escrita.
