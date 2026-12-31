# Etapa 7 — Revisão transversal da modelagem física

**20 decisões aprovadas · encerramento aprovado** · v1.1 · 30/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [sequência da etapa](INDEX.md) cobre os oito domínios da [ARQ-02](../architecture/ARQ-02-backend.md). A matriz distingue quem mantém os dados de quem os consulta pelos contratos públicos. Aplicam-se as [REV-03, REV-04, REV-07 e REV-08](../architecture/REVIEW.md) e as [regras de negócio](../business-rules/REVIEW.md).

| Domínio e decisões | Responsabilidade e dependência | Critério para os contratos |
|---|---|---|
| Identity · [MD-01](01-chaves.md), [MD-02](02-acesso.md), [MD-03](03-papeis-sessoes.md) | Mantém sessões, vínculos e papéis. Cada domínio verifica o recurso. | Recusar vínculo entre espaços e revalidar permissões após revogação, inclusive nos workers. |
| Financial · [MD-04](04-lancamentos.md), [MD-05](05-contas.md), [MD-06](06-precisao.md), [MD-07](07-criptoativos.md), [MD-08](08-cotacoes.md), [MD-09](09-compromissos.md), [MD-10](10-faturas.md) | Mantém fatos, posições por carteira, cotações e liquidações. Automation executa as coletas autorizadas. | Preservar precisão decimal, moeda e valores liquidados. Uma nova cotação não reescreve o histórico. |
| Planning · [MD-11](11-simulacoes.md), [MD-12](12-planejamento.md) | Consome fatos de Financial para projetar o saldo e acompanhar metas. | Projetar apenas o residual em aberto. Identificar a versão da simulação e impedir que ela altere o realizado. |
| Documents · [MD-13](13-metadados.md), [MD-14](14-geracoes.md) | Mantém perfis por tipo, versões e gerações de busca usadas por Intelligence. | Validar acesso ao documento e à versão antes de recuperar trechos, mesmo quando o vetor é reaproveitado. |
| Intelligence · [MD-15](15-memorias.md), [MD-16](16-consumo-ia.md) | Revalida fontes e contabiliza tentativas conforme políticas de Administration. | Bloquear fontes revogadas. Validar propostas no servidor e exigir confirmação do usuário para mudanças financeiras. |
| Analytics · [MD-17](17-indicadores.md) | Reconstrói indicadores com dados autorizados dos domínios de origem. | Consultar a origem se o resumo estiver desatualizado ou não cobrir o escopo permitido. |
| Automation · [MD-18](18-filas.md) | Controla reservas, tentativas e entregas. O domínio de origem confirma o efeito de negócio. | Distinguir nova tentativa de nova intenção e impedir publicação por reserva vencida. |
| Administration · [MD-19](19-auditoria.md), [MD-20](20-configuracoes.md) | Mantém trilha restrita, políticas e ativações. Intelligence mantém o consumo. | Identificar a versão efetiva sem duplicar vigência ou reiniciar saldos. Restringir o descarte à finalidade autorizada. |

## Cenários de integração para a especificação

1. Ativar uma cota menor durante uma chamada. A tentativa aceita conserva a versão original e os períodos UTC. Uma nova tentativa consulta a versão vigente, incluindo o consumo e as reservas existentes. Reverter a política não gera crédito.
2. Revogar o acesso a um documento durante uma análise. Impedir a publicação de conteúdo derivado, suspender o uso da fonte em memórias e conciliar eventual custo sem registrar o trecho na auditoria.
3. Efetivar uma baixa parcial e interromper o recálculo do painel após a notificação. Retomar somente a entrega pendente, conferir o residual projetado e preservar a baixa sem repetir o aviso.

## Limites da revisão e encerramento aprovado

O [inventário da ARQ-04](../architecture/ARQ-04-data.md) contém tabelas candidatas. As decisões estruturais ainda não constituem um dicionário completo de colunas, nulabilidade, índices e restrições. Antes das migrações, completar esses detalhes por operação e conferir em especial as linhas de importação, as notificações e os registros de suporte e sugestões. Preservar o [atendimento direto pelo administrador geral](../adr/ADR-345.md) e a [separação do feedback de IA](../adr/ADR-234.md).

Permanecem em aberto os prazos por categoria do [ADR-216](../adr/ADR-216.md), os valores das cotas e as medições de carga [L13 e L15](../architecture/GAPS.md). Os cenários acima são critérios futuros. A revisão documental não mede desempenho nem executa migrações.

**Opção B aprovada em 30/12/2026.** Encerrar a etapa 7 com as 20 decisões estruturais e detalhar os campos restantes junto aos [contratos Protobuf da etapa 8](../contracts/INDEX.md). Se um campo alterar autorização, retenção, custo ou integridade financeira, submeter a mudança ao proprietário antes de incorporá-la. A opção A previa completar o dicionário integral antes de abrir a etapa 8, com risco de retrabalho quando as operações forem especificadas.
