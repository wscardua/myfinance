# ARQ-10 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 62 decisões** · v1.4 · 28/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [ARQ-10](ARQ-10-security.md) define permissões por workspace, recurso e ação. O servidor revalida o acesso também em workers, consultas de IA, memórias, exportações e notificações. Somente o administrador geral acessa a análise de feedback. Ele só pode ler o trecho explicitamente compartilhado no caso que lhe foi atribuído. O MFA permanece integralmente fora da V1.0, inclusive para administração e ações sensíveis, conforme o [ADR-192](../adr/ADR-192.md).

## Decisões por questão

| Questão | Decisão aprovada |
|---|---|
| ARQ-10.01 | [ADR-174 — Visibilidade de recursos em workspaces compartilhados](../adr/ADR-174.md) |
| ARQ-10.02 | [ADR-175 — Privacidade por padrão na criação e importação de recursos](../adr/ADR-175.md) |
| ARQ-10.03 | [ADR-176 — Delegação do compartilhamento por recurso](../adr/ADR-176.md) |
| ARQ-10.04 | [ADR-177 — Encerramento de delegações por perda de permissão](../adr/ADR-177.md) |
| ARQ-10.05 | [ADR-178 — Titularidade explícita de recursos criados por rotinas automáticas](../adr/ADR-178.md) |
| ARQ-10.06 | [ADR-179 — Renovação da aceitação por mudança de escopo da rotina](../adr/ADR-179.md) |
| ARQ-10.07 | [ADR-180 — Continuidade da rotina durante a espera por nova aceitação](../adr/ADR-180.md) |
| ARQ-10.08 | [ADR-181 — Substituição de proposta pendente em uma única operação](../adr/ADR-181.md) |
| ARQ-10.09 | [ADR-182 — Nova seleção de membros após retorno ao workspace](../adr/ADR-182.md) |
| ARQ-10.10 | [ADR-183 — Revalidação da consulta após suspensão temporária](../adr/ADR-183.md) |
| ARQ-10.11 | [ADR-184 — Transferência voluntária de projeto com aceite do destinatário](../adr/ADR-184.md) |
| ARQ-10.12 | [ADR-185 — Consulta a projetos com titularidade pendente](../adr/ADR-185.md) |
| ARQ-10.13 | [ADR-186 — Regularização da titularidade de projeto com aprovação de outro participante](../adr/ADR-186.md) |
| ARQ-10.14 | [ADR-187 — Indicação prévia de sucessor para projeto sem outro aprovador](../adr/ADR-187.md) |
| ARQ-10.15 | [ADR-188 — Permissão individual para editar o planejamento de um projeto](../adr/ADR-188.md) |
| ARQ-10.16 | [ADR-189 — Confirmação individual dos editores pelo novo titular](../adr/ADR-189.md) |
| ARQ-10.17 | [ADR-190 — Autenticação multifator por tipo de acesso e ação](../adr/ADR-190.md) · Melhoria futura |
| ARQ-10.18 | [ADR-191 — Ações sensíveis que exigem autenticação multifator](../adr/ADR-191.md) · Melhoria futura |
| ARQ-10.19 | [ADR-192 — MFA como melhoria futura e aproveitamento limitado da verificação](../adr/ADR-192.md) · Melhoria futura |
| ARQ-10.20 | [ADR-193 — Gestão individual e conjunta das sessões ativas](../adr/ADR-193.md) |
| ARQ-10.21 | [ADR-194 — Interrupção dos fluxos de uma sessão encerrada](../adr/ADR-194.md) |
| ARQ-10.22 | [ADR-195 — Encerramento das sessões após recuperação de senha](../adr/ADR-195.md) |
| ARQ-10.23 | [ADR-196 — Nova sessão após troca voluntária de senha](../adr/ADR-196.md) |
| ARQ-10.24 | [ADR-197 — Avisos privados após alteração ou recuperação de senha](../adr/ADR-197.md) |
| ARQ-10.25 | [ADR-198 — Confirmação da troca nos dois endereços de e-mail](../adr/ADR-198.md) |
| ARQ-10.26 | [ADR-199 — Código de recuperação para substituir a confirmação do e-mail anterior](../adr/ADR-199.md) |
| ARQ-10.27 | [ADR-200 — E-mail alternativo pré-verificado para recuperação de acesso](../adr/ADR-200.md) |
| ARQ-10.28 | [ADR-201 — Substituição e remoção do e-mail alternativo](../adr/ADR-201.md) |
| ARQ-10.29 | [ADR-202 — Exportação integral ou seletiva por workspace](../adr/ADR-202.md) |
| ARQ-10.30 | [ADR-203 — Autorização específica para exportar recursos de terceiros](../adr/ADR-203.md) |
| ARQ-10.31 | [ADR-204 — Permissões separadas para exportar recursos próprios e de terceiros](../adr/ADR-204.md) |
| ARQ-10.32 | [ADR-205 — Revisão da exportação após revogação de acesso](../adr/ADR-205.md) |
| ARQ-10.33 | [ADR-206 — Exportação de dados estruturados em CSV e JSON](../adr/ADR-206.md) |
| ARQ-10.34 | [ADR-207 — Pacote ZIP com índice e inventário de exportação](../adr/ADR-207.md) |
| ARQ-10.35 | [ADR-208 — Entrega da exportação no aplicativo com aviso por e-mail](../adr/ADR-208.md) |
| ARQ-10.36 | [ADR-209 — Disponibilidade do ZIP por 24 horas e exclusão automática](../adr/ADR-209.md) |
| ARQ-10.37 | [ADR-210 — Tolerância para download em andamento no vencimento do ZIP](../adr/ADR-210.md) |
| ARQ-10.38 | [ADR-211 — Desativação e exclusão independentes de workspaces](../adr/ADR-211.md) |
| ARQ-10.39 | [ADR-212 — Delegação para desativar e reativar workspaces compartilhados](../adr/ADR-212.md) |
| ARQ-10.40 | [ADR-213 — Retomada de automações após revisão](../adr/ADR-213.md) |
| ARQ-10.41 | [ADR-214 — Exclusão de workspace compartilhado exclusiva do proprietário](../adr/ADR-214.md) |
| ARQ-10.42 | [ADR-215 — Verificação da exclusão por domínio e etapa](../adr/ADR-215.md) |
| ARQ-10.43 | [ADR-216 — Retenção por categoria e finalidade após exclusão](../adr/ADR-216.md) |
| ARQ-10.44 | [ADR-217 — Verificação automática de exclusões ao restaurar backups](../adr/ADR-217.md) |
| ARQ-10.45 | [ADR-218 — Retenção do registro de exclusões vinculada às cópias recuperáveis](../adr/ADR-218.md) |
| ARQ-10.46 | [ADR-219 — Exclusão guiada da conta do proprietário de workspaces compartilhados](../adr/ADR-219.md) |
| ARQ-10.47 | [ADR-220 — Cancelamento de transferências pendentes vinculadas à exclusão da conta](../adr/ADR-220.md) |
| ARQ-10.48 | [ADR-221 — Confirmação final da exclusão da conta](../adr/ADR-221.md) |
| ARQ-10.49 | [ADR-222 — Vencimento do pedido de exclusão da conta na confirmação final](../adr/ADR-222.md) |
| ARQ-10.50 | [ADR-223 — Sete dias para confirmar a exclusão da conta](../adr/ADR-223.md) |
| ARQ-10.51 | [ADR-224 — Revisão de feedback pelo administrador geral responsável pelo caso](../adr/ADR-224.md) |
| ARQ-10.52 | [ADR-225 — Revogação do compartilhamento de feedback sem retirar o voto](../adr/ADR-225.md) |
| ARQ-10.53 | [ADR-226 — Eliminação da cópia de feedback após revogação](../adr/ADR-226.md) |
| ARQ-10.54 | [ADR-227 — Limite de retenção da cópia de feedback](../adr/ADR-227.md) |
| ARQ-10.55 | [ADR-228 — Contexto mínimo para explicar a próxima etapa da configuração inicial](../adr/ADR-228.md) |
| ARQ-10.56 | [ADR-229 — Explicação de variações de gastos sem enviar valores à IA externa](../adr/ADR-229.md) |
| ARQ-10.57 | [ADR-230 — Explicação de totais parciais da carteira por motivo](../adr/ADR-230.md) |
| ARQ-10.58 | [ADR-231 — Geração de resumos documentais sem ferramentas](../adr/ADR-231.md) |
| ARQ-10.59 | [ADR-232 — Aviso de instrução indevida identificada em documento](../adr/ADR-232.md) |
| ARQ-10.60 | [ADR-233 — Sinalização de possível engano no aviso documental](../adr/ADR-233.md) |
| ARQ-10.61 | [ADR-234 — Feedback exclusivo do administrador geral e canais de atendimento separados](../adr/ADR-234.md) |
| ARQ-10.62 | [ADR-235 — Central de Ajuda e Sugestões integrada](../adr/ADR-235.md) |

## Riscos e verificações propostas

| Questões | Risco | Verificação proposta |
|---|---|---|
| 01 a 16 | Acesso residual após troca de papel, titular ou vínculo | Revogar uma permissão e verificar consultas, derivados, tarefas pendentes e edição de projetos. |
| 17 a 28 | Acesso por sessão anterior após recuperação de conta | Verificar a interrupção de fluxos abertos, as confirmações e os avisos privados. Manter 17 a 19 como melhoria futura. |
| 29 a 37 | Download de dados após revogação | Revogar o acesso durante o download e conferir a interrupção, distinguindo a revogação do vencimento por tempo. |
| 38 a 50 | Reativação de dados excluídos ou exclusão indevida | Restaurar uma cópia anterior à exclusão em ambiente isolado. Verificar pendências, autorizações e confirmação final da conta. |
| 51 a 54 | Exposição de feedback após término da autorização | Verificar revogação, encerramento do caso e limite de 30 dias, preservando o voto mantido. |
| 55 a 57 | Envio excessivo de dados a provedores | Conferir as categorias permitidas por tarefa, inclusive nas rotas alternativas, e a continuidade sem IA externa. |
| 58 a 60 | Instruções de documentos provocarem ações ou alertas incorretos | Comparar resumos sintéticos com e sem instruções indevidas e verificar que sinalizar um aviso preserva o voto e as proteções. |
| 61 | Expor avaliações à equipe de atendimento ou misturar indicadores | Verificar que somente o administrador geral consulta o feedback e que sugestões e chamados não geram votos. |
| 62 | Expor o histórico de outro solicitante | Conferir filas separadas, recusar acesso por protocolo de terceiros e revalidar a permissão do [administrador geral](../adr/ADR-345.md) ao responder. |

## Pendências

As verificações funcionais acima ainda não foram executadas. As [lacunas L03, L05, L06, L09 e L14](GAPS.md) seguem abertas para detalhamento e validação. Preservar a [revisão estrutural](REVIEW.md), os contratos dos oito domínios, os cálculos no motor financeiro e a confirmação de alterações financeiras sugeridas pela IA.

Em 27/12/2026, o proprietário acrescentou os requisitos de sugestões e suporte antes do encerramento. A ARQ-10.62 aprovou a central integrada na V1.0.

**Aprovação** — Em 27/12/2026, o proprietário aprovou o encerramento conceitual da ARQ-10 e autorizou a abertura da [ARQ-11](ARQ-11-clients.md). A implementação aguarda a conclusão da arquitetura e da especificação.
