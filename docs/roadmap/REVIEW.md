# Etapa 10 — Passagem ao desenvolvimento e testes

**Opção B aprovada · etapa 10 encerrada** · v1.1 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

O [roadmap](INDEX.md) está aprovado da V0.1 à V1.0. O [backlog](BACKLOG.md) relaciona 29 funcionalidades às entregas principais, com 15 lacunas abertas. O [primeiro fluxo](V01.md) detalha os critérios de aceite. As FEATURES 10, 11 e 25 e o MFA continuam adiados.

## Decisão do proprietário

| Opção | Ordem de trabalho | Risco |
|---|---|---|
| A · Concluir todos os detalhes da V0.1 antes de programar | Manter a etapa 10 aberta até concluir inclusive as especificações de acesso, suporte, administração e cadastros. | Adia a verificação prática dos contratos e das migrações. |
| B · Iniciar a etapa 11 localmente por operação | Aprovar os critérios, encerrar a etapa 10 e autorizar o desenvolvimento e os testes locais da V0.1. Começar pela fundação técnica. Completar a especificação de cada operação antes de implementá-la. | Uma dependência identificada durante a integração pode exigir revisão. Manter bloqueadas as operações incompletas. |

**Opção B aprovada em 31/12/2026.** A etapa 11 está aberta. Por orientação do proprietário, iniciar a implementação e os testes locais da V0.1 no [próximo contexto](../development/INDEX.md). Neste ponto foram preparados apenas os documentos de continuidade. A primeira entrega técnica cria a estrutura local do monorepo, o servidor modular Python, os contratos comuns, a persistência isolada e os testes de CI. Seguir a [ARQ-01](../architecture/ARQ-01-solution.md), a [ARQ-02](../architecture/ARQ-02-backend.md) e a [ARQ-03](../architecture/ARQ-03-grpc.md).

## Condições de aceite

- Executar os testes locais com dados sintéticos, incluindo contrato, migração em banco isolado e isolamento entre espaços. Integrar os alvos aplicáveis de [CI](../../ci/README.md) com testes reais. Identificar explicitamente verificações ainda indisponíveis.
- Prosseguir com sessão e autorização, conta, abertura, despesa e consulta nessa ordem. Verificar o portal administrativo separadamente. Exigir os resultados do primeiro fluxo e as evidências do backlog antes de aceitar a V0.1.
- Manter a [decisão da etapa 9](../ux/REVIEW.md) sobre especificação por operação. Registrar pendências e resultados reproduzíveis. Apresentar ao proprietário mudanças fundamentais de escopo, risco, custo ou autorização.
- Preservar o trabalho local. Nenhuma opção autoriza enviar o histórico ao GitHub, publicar artefatos, provisionar infraestrutura ou ativar produção.
