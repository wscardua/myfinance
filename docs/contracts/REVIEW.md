# Etapa 8 — Revisão transversal dos contratos Protobuf e gRPC

**39 decisões aprovadas · encerramento aprovado** · v1.3 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

As [39 decisões](INDEX.md) estabelecem contratos comuns e fluxos específicos nos oito domínios da [ARQ-02](../architecture/ARQ-02-backend.md). O [mapa de cobertura](COVERAGE.md) relaciona os 29 recursos da V1.0 e as três funcionalidades adiadas. Apenas as decisões registradas estão aprovadas. A especificação de todas as operações, mensagens e tabelas ainda está incompleta.

## Decisão de encerramento

| Opção | Sequência | Consequência |
|---|---|---|
| A · Completar a especificação agora | Manter a etapa 8 aberta até detalhar todos os métodos, campos e vínculos físicos da V1.0. | Antecipa a conferência técnica. Mudanças durante o desenho dos fluxos podem exigir revisão de mensagens e consultas. |
| B · Completar por fluxo na etapa 9 | Encerrar a etapa 8 com as 39 decisões e completar as pendências junto à especificação de cada fluxo de experiência e design system. | Reduz rodadas isoladas de validação. Exige rastrear pendências para que telas e contratos permaneçam compatíveis. |

**Opção B aprovada em 30/12/2026.** Vincular cada fluxo a uma funcionalidade, a seus contratos e aos registros físicos que utiliza. Antes de encerrar a etapa 9, conferir as pendências do mapa e documentar a cobertura de cada operação da V1.0. Detalhes técnicos reversíveis seguem diretamente para a especificação. Submeter ao proprietário mudanças de escopo, autorização, integridade, retenção, disponibilidade ou custo. A [etapa 9](../ux/INDEX.md) foi aberta com a UX-01.

**Atualização de prazo · 31/12/2026.** A [revisão aprovada da etapa 9](../ux/REVIEW.md) substitui o prazo acima. Concluir os detalhes de cada operação antes da respectiva implementação, conforme o [backlog](../roadmap/BACKLOG.md). Manter as 39 decisões e as exigências de cobertura.

## Matriz dos oito domínios

Aplicar a [ARQ-03](../architecture/ARQ-03-grpc.md), a [revisão arquitetural](../architecture/REVIEW.md) e a [modelagem física](../data-model/REVIEW.md). A matriz resume as decisões e identifica o trabalho restante, sem transferir a propriedade dos dados entre domínios.

| Domínio | Decisões relevantes | Complemento por fluxo e critério de aceite |
|---|---|---|
| Identity | PB-05 e PB-17 | Detalhar ciclo da conta, papéis e revogação. Impedir acesso a recursos de outro espaço ou a resultados preparados antes da revogação. Manter [MFA como melhoria futura](../adr/ADR-192.md). |
| Financial | PB-06 a PB-12, PB-23 a PB-31, PB-33, PB-35 e PB-38 | Completar cadastros, recorrências, recebimentos parciais, devoluções, compras parceladas, ativos e cotações manuais. Reconciliar posições e saldos com as partidas sem duplicar fatos nem alterar liquidações. |
| Planning | PB-12, PB-13, PB-23, PB-30, PB-32 e PB-33 | Detalhar planos, permissões, metas e versões salvas. Preservar hipóteses e cortes de comparação. Separar as simulações dos fatos efetivos. |
| Documents | PB-14, PB-15 e PB-34 | Detalhar histórico, origem das evidências e reprocessamento por perfil. Uma leitura tardia não substitui uma correção humana compatível. |
| Intelligence | PB-16 a PB-18, PB-21, PB-26, PB-35, PB-36 e PB-39 | Completar consulta e revisão de memórias e padrões. Revalidar fontes na entrega e impedir confirmação financeira pelo modelo. |
| Analytics | PB-10, PB-13 e PB-22 | Detalhar série histórica e dimensões da saúde financeira. Omitir totais dependentes de dados revogados e distinguir ausência de zero. |
| Automation | PB-19, PB-31 e PB-37 | Especificar preferências e condições de disparo. Revalidar usuário, escopo, relevância e leitura antes de cada entrega. |
| Administration | PB-18, PB-20, PB-21, PB-31 e PB-39 | Completar consulta de versões e auditoria. Manter [atendimento direto](../adr/ADR-345.md) e [feedback de IA exclusivo do administrador geral](../adr/ADR-234.md), separados das solicitações dos usuários. |

## Verificação por fluxo

1. Identificar cliente, domínio, método, modalidade, permissões e referência à funcionalidade. Documentar números de campo, tipos, presença, limites e exemplos de resposta conforme as [convenções comuns](04-compatibilidade.md).
2. Para cada escrita, indicar versão esperada, escopo da intenção, momento de confirmação e recuperação após desconexão. Distinguir erro definitivo, estado desconhecido e conflito conforme [PB-01](01-gravacoes.md) e [PB-02](02-conflitos.md). Para listas, registrar estabilidade e cursores conforme [PB-03](03-paginacao.md).
3. Mapear os dados persistidos a tabelas, tipos, nulabilidade, chaves, restrições, índices e retenção. Identificar os dados transitórios e conferir o descarte sem perda de histórico aplicável.
4. Especificar os estados visíveis de sucesso, ausência, erro, perda de acesso, conflito e retomada. Relacionar cada um aos resultados seguros do servidor. Atualizar a linha correspondente no [mapa](COVERAGE.md) com a evidência documental.

## Cenários de integração previstos

- Na [PB-39](39-ativacao.md), suspender uma rota durante a revisão de novas cotas. A confirmação antiga deve falhar sem reativar a rota nem alterar as cotas. Se a resposta se perder após uma ativação válida, recuperar o mesmo recibo e conferir uma única vigência por configuração.
- Confirmar uma seleção da [PB-35](35-propostas.md), interromper a conexão e consultar o recibo. Recuperar os mesmos identificadores sem duplicar efeitos ou notificações.
- Revogar acesso a um documento durante uma análise. Impedir a entrega dos derivados, reavaliar memórias afetadas e registrar somente metadados autorizados na auditoria.
- Reimportar uma compra excluída do aprendizado. Preservar a escolha pessoal e o efeito financeiro original. Confirmar que o consolidado continua contando a despesa uma vez.

## Limites da revisão

A revisão é documental. A validação com Buf, geração de clientes, migrações e testes de interoperabilidade seguem para desenvolvimento. A [UX-29](../ux/29-auditoria.md) definiu três prazos para a auditoria. Permanecem pendentes a validação antes da ativação, os prazos das categorias restantes, os valores das cotas, os parâmetros das fontes de cotações e as medições de [L13 e L15](../architecture/GAPS.md). A aprovação desta revisão não autoriza publicação, contratação de serviços ou implementação antecipada.
