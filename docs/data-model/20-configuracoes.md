# MD-20 — Configurações administrativas e cotas

**Opção B aprovada** · v1.5 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [FEATURE 31](../features/FEATURE-31.md) reúne configurações administrativas, rotas de IA e cotas. O [ADR-060](../adr/ADR-060.md) separa avaliação e ativação de rotas. A [MD-16](16-consumo-ia.md) atribui as políticas a Administration e a contabilização a Intelligence. A decisão trata de como identificar a versão vigente e preservar a aplicada a cada operação.

| Opção | Estrutura | Consequência |
|---|---|---|
| A · Histórico por família | Cada família de configurações controla suas versões e ativações em tabelas próprias. | Facilita regras específicas, mas repete controles de concorrência, histórico e reversão. |
| B · Histórico comum com dados específicos | Administration compartilha o controle de versões e ativações. Cada família mantém seus próprios campos e restrições. | Uniformiza a troca de versão. Exige impedir vínculos entre famílias e escopos incompatíveis. |

## Decisão aprovada · 30/12/2026

**Opção B.** Compartilhar o mecanismo de publicação. Manter as regras de cada família nos respectivos contratos e os segredos fora das configurações, conforme a [ARQ-02](../architecture/ARQ-02-backend.md).

### Recorte físico aprovado

| Tabela em administration | Dados e integridade |
|---|---|
| settings | Chave UUID estável por família, chave funcional, ambiente e escopo. Exigir unicidade inclusive para configurações globais. Aplicar as [chaves de workspace](01-chaves.md) quando cabíveis. |
| setting_versions | Versão imutável identificada pela chave da configuração e número inteiro positivo. Registrar autor e criação em timestamptz. Validar a família por chave estrangeira composta. |
| setting_activations | Registrar versão, responsável, início e término opcional em timestamptz. Impedir intervalos sobrepostos por configuração. Índice único parcial para a vigência aberta. Suspensão encerra a vigência. |
| quotas | Vincular à versão da política os limites diários e mensais por dimensão aplicável, com unidade e [precisão decimal](06-precisao.md). Manter a identidade da cota estável entre versões. |
| routing_rules | Vincular à versão as rotas ordenadas por tarefa e ambiente, com referência à configuração exata avaliada. Exigir prioridade única no conjunto. |

- Ativar somente uma versão completa e compatível. Validar permissões, elegibilidade e versão vigente esperada no servidor. Trocar a vigência e registrar a [auditoria](19-auditoria.md) na mesma transação. Uma reversão abre nova vigência de uma versão ainda elegível.
- Registrar as versões utilizadas em cada tentativa. Revalidar a rota e as cotas antes de nova chamada. Manter consumo e reservas do período ao alterar limites. Se o novo teto ficar abaixo do comprometido, bloquear novas reservas sem apagar custos ou pendências.
- Preservar os [períodos UTC e limites simultâneos](../business-rules/05-administracao-governanca.md). Valores de cotas continuam sujeitos a [L15](../architecture/GAPS.md).

A [PB-04](../contracts/04-compatibilidade.md) consulta as configurações vigentes e as permissões para compor as capacidades do cliente. A revisão da resposta é transitória e não concede acesso.

**Ativação conjunta · [PB-39](../contracts/39-ativacao.md).** Indexar setting_activations por activation_set_id UUID. Em activation_previews, manter id UUID primário, autor UUID, ambiente TEXT, referências às versões e dependências e expires_at TIMESTAMPTZ indexado. Aplicar a mesma data e hora de transição a todas as vigências confirmadas. Registrar a auditoria na mesma transação.

### Cotas compartilhadas de IA · [UX-30](../ux/30-cotas-ia.md)

Na versão de cada cota compartilhada diária ou mensal de administration.quotas, registrar automatic_limit NUMERIC opcional na mesma unidade e precisão do limite geral. Validar valor não negativo e inferior ao limite geral positivo para preservar margem. Com limite geral zero, só aceitar zero ou ausência. Ausência e zero suspendem as automações opcionais nessa cota. Não aplicar esse campo ao orçamento separado de avaliações. Preservar identidade da cota e os compromissos do período na alteração ou reversão.

### Cotações públicas · [UX-26](../ux/26-consultas-cotacoes.md)

Em administration.quote_quota_policies, usar chave composta pela configuração e versão de setting_versions, com fonte, contrato e identidade estável da cota em UUID, unidade e regra de renovação em TEXT, limite geral, capacidade protegida e teto extra em NUMERIC não negativos. Exigir todos os campos na publicação, com zero para teto extra omitido. Cada parcela deve caber no limite geral. A disponibilidade efetiva respeita simultaneamente as restrições da fonte e do contrato. As fontes que compartilham um limite contratual devem referenciar a mesma cota global. Validar compatibilidade de unidade e período. Não transferir consumo entre períodos nem reiniciá-lo ao mudar a versão. Manter credenciais fora da política.

### Verificações previstas

Duas ativações partem da mesma versão. Confirmar apenas a primeira e exigir releitura antes da segunda. Reduzir uma cota durante uma chamada, conciliar a tentativa no período original e conferir que a reversão da política não recompõe o saldo já consumido. Verificar que uma rota suspensa não volta a operar pela simples leitura do histórico.
