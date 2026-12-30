# MD-19 — Auditoria e retenção

**Pendente de aprovação** · v1.0 · 30/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-04](../architecture/ARQ-04-data.md) separa auditoria, histórico financeiro e logs operacionais. A [ARQ-10](../architecture/ARQ-10-security.md) e o [ADR-216](../adr/ADR-216.md) exigem finalidade e término definidos para conservar dados após exclusão. A decisão física trata de onde guardar os registros e como aplicar o descarte sem ampliar o acesso.

| Opção | Organização | Consequência |
|---|---|---|
| A · Por domínio | Cada domínio mantém sua tabela de auditoria e executa o descarte. | Facilita ajustes locais. Investigar uma ação entre domínios exige combinar registros e conferir várias rotinas de retenção. |
| B · Compartilhada | Administration mantém uma tabela comum com escopo e política por registro. | Facilita rastrear uma operação e verificar o descarte. Concentra dados e exige restringir consultas por finalidade e escopo. |

## Recomendação para validação

**Opção B.** Cada domínio identifica os fatos auditáveis pelo contrato público de Administration, conforme a [REV-03](../architecture/REVIEW.md). Registrar alterações locais críticas na mesma transação do fato. Distinguir tentativas negadas de operações efetivadas. Preservar a [fila de entregas](18-filas.md) separada da trilha de auditoria.

### Recorte físico proposto

Em `administration.audit_events`, exigir os campos abaixo, salvo as exceções indicadas.

| Grupo | Campos e restrições |
|---|---|
| Identificação | Chave primária UUID, instante timestamptz, domínio, ação e resultado com códigos controlados. Correlacionar etapas pelo UUID da operação, sem impedir múltiplos eventos. |
| Escopo | Tipo de escopo obrigatório. Referência UUID do workspace obrigatória para eventos do workspace e ausente em rotinas globais. Tipo e referência do recurso preenchidos juntos quando houver alvo específico. Usar referências históricas sem exclusão em cascata. |
| Autoria | Tipo de ator e identificador opaco quando identificado. Distinguir usuário, administrador e serviço. Exigir motivo codificado nas ações que requerem justificativa. |
| Retenção | Categoria, finalidade e versão da política aplicável. Registrar prazo em timestamptz ou condição de término identificável. Indexar vencimentos por categoria e condições por evento de término. |

- Indexar por escopo, workspace, instante e id para consultas cronológicas e por operação para investigação autorizada. Revalidar finalidade, escopo e permissões por recurso em cada consulta conforme a [REV-04](../architecture/REVIEW.md). A referência histórica não concede acesso ao conteúdo.
- Permitir apenas inclusão no fluxo operacional. Registrar correções como novos eventos vinculados. Restringir o descarte à rotina autorizada e verificar a remoção conforme o [ADR-215](../adr/ADR-215.md). Após exclusão, eliminar o que não tiver retenção justificada. Os prazos por categoria permanecem pendentes de validação.
- Excluir credenciais, documentos, mensagens e trechos de feedback da trilha. Preservar a revisão de feedback exclusiva do [administrador geral responsável](../adr/ADR-224.md). A auditoria não acrescenta revisor ao [atendimento](../features/FEATURE-31.md).

### Verificação prevista

O administrador geral consulta um trecho compartilhado e o usuário revoga a autorização. Verificar que a consulta ficou registrada sem o trecho, que uma nova leitura é bloqueada e que a [eliminação da cópia](../adr/ADR-226.md) não depende do prazo da auditoria. Após excluir o workspace, verificar a justificativa de cada registro remanescente e confirmar o descarte ao terminar sua finalidade.
