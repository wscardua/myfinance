---
name: orgfin-operations
description: Validar CI local, empacotamento, migração, observabilidade e recuperação.
---

# orgfin-operations

Comece pela [referência da tarefa](../../../docs/architecture/ARQ-12-operations.md) e aplique as [regras do projeto](../../../AGENTS.md).

Consulte ci/README.md. Use bash ci/validate.sh localmente. Verifique pré-requisitos e diferencie simulador, testes reais e recuperação comprovada. Proteja dados e credenciais nos logs.

Reporte falhas e condições de reversão. Mantenha deploy, publicação e provisionamento fora da etapa local.
