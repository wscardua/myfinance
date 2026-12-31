# Etapa 9 — Revisão da experiência e do design system

**45 decisões aprovadas · encerramento conceitual aprovado** · v1.1 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [sequência de UX](INDEX.md) e o [mapa de contratos](../contracts/COVERAGE.md) incluem as 29 funcionalidades da V1.0. As funcionalidades 10, 11 e 25 permanecem adiadas. Há operações sem especificação completa. A presença de uma funcionalidade no mapa indica cobertura temática.

## Decisão do proprietário

A [revisão da etapa 8](../contracts/REVIEW.md) previa documentar cada operação antes de encerrar a etapa 9. A opção B altera esse prazo e mantém o escopo aprovado.

| Opção | Sequência | Risco |
|---|---|---|
| A · Completar a especificação agora | Manter a etapa 9 aberta até conferir todos os campos, estados de tela, métodos e vínculos físicos por operação. Agrupar revisões por domínio. | Adiar a priorização do roadmap e detalhar cedo fluxos de menor prioridade. |
| B · Concluir a revisão conceitual e detalhar por entrega | Abrir a etapa 10 de roadmap, backlog e critérios de aceite. Vincular as lacunas abaixo às entregas correspondentes e completar a especificação de cada operação antes de liberá-la para implementação. | Uma dependência descoberta tarde pode alterar a ordem das entregas. Mapear primeiro as dependências entre domínios e bloquear itens incompletos. |

**Opção B aprovada em 31/12/2026.** Encerrada conceitualmente a etapa 9 e aberta a [etapa 10](../roadmap/INDEX.md). Priorizar contratos compartilhados, autorização e integridade financeira. O [backlog](../roadmap/BACKLOG.md) acompanha as pendências por entrega. Esta aprovação não autoriza iniciar o desenvolvimento.

## Conferência por domínio

A coluna FEATURE agrupa as funcionalidades por fluxo principal para contagem. As responsabilidades compartilhadas continuam regidas pela [REV-03](../architecture/REVIEW.md).

| Domínio | FEATURE | Evidência de decisões | Conferência restante por entrega |
|---|---|---|---|
| Identity | 30 | UX-23, UX-27, UX-28 e PB-05 | Completar ciclo de conta e papéis. Conferir perda de acesso durante a revisão e a retomada de sessão. Manter MFA adiado. |
| Financial | 02, 03, 04, 05, 06, 07, 08, 09, 29, 32 | UX-01, UX-05, UX-08 a UX-10, UX-14, UX-15, UX-33 a UX-38 e [UX-45](45-moeda-referencia.md) | Conferir criação e consulta de contas, correções de lançamentos e dependências dos saldos por moeda. Repetir uma confirmação após reconexão sem duplicar efeitos. |
| Planning | 12, 13, 14, 15, 16 | UX-11 a UX-13, UX-42 a UX-44 e PB-32 a PB-33 | Conferir permissões por plano e recomposição de projeções após revisão. Isolar hipóteses, reservas e fatos liquidados. |
| Documents | 17, 18, 19, 28 | UX-06, UX-07, UX-16, UX-39 e PB-34 | Detalhar origem, histórico e reprocessamento por perfil. Preservar correções humanas e revalidar acesso às evidências. |
| Intelligence | 20, 21, 22, 26 | UX-04, UX-17, UX-18, UX-40 e PB-35 a PB-36 | Completar correções individuais, revisão de propostas e descarte de memórias. Revalidar fontes e exigir confirmação financeira. |
| Analytics | 01, 23, 27 | UX-03, UX-22, UX-41 e PB-22 | Conferir dependências dos indicadores com histórico insuficiente, posições sem taxa e acesso revogado. Distinguir zero de indisponibilidade. |
| Automation | 24 | UX-21, UX-31, UX-32 e PB-37 | Completar condições de disparo e cancelamento. Revalidar autorização e relevância antes de reenviar. |
| Administration | 31 | UX-19, UX-20, UX-24, UX-26, UX-29, UX-30 e PB-39 | Conferir consulta de versões e auditoria. Preservar atendimento direto pelo administrador geral e acesso exclusivo dele ao feedback da IA. Manter sugestões e suporte separados. |

## Evidência exigida para cada operação

Registrar FEATURE, UX e domínio, perfil autorizado, campos e estados da tela, método e mensagens numeradas, armazenamento e versões, recuperação de erros e critérios de aceite. Identificar dependências entre entregas e marcar explicitamente o que falta. Conferir os componentes compartilhados da [UX-01](01-area-de-trabalho.md), [UX-02](02-densidade.md) e [UX-25](25-paleta.md), incluindo teclado, leitor de tela, zoom e temas aplicáveis.

A conferência documental não comprova execução dos contratos, acessibilidade em clientes reais ou comportamento do servidor. Esses testes dependem da implementação futura.
