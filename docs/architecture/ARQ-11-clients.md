# ARQ-11 — Arquitetura dos clientes

**Em análise · ARQ-11.01 pendente** · v1.0 · 27/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

Em 27/12/2026, o proprietário aprovou o [encerramento da ARQ-10](ARQ-10-review.md) e autorizou a abertura da ARQ-11.

A [ARQ-01](ARQ-01-solution.md) prevê clientes leves conectados ao servidor, com cache temporário de apresentação e sem banco financeiro embarcado. A [ARQ-02](ARQ-02-backend.md) prevê monorepo. A [ARQ-03](ARQ-03-grpc.md) orienta a comunicação de cada cliente.

| Cliente | Escopo | Diretriz |
|---|---|---|
| Aplicativo desktop | V1.0 | Electron, React, TypeScript e Vite. Preferir gRPC no processo principal. Expor à interface somente operações específicas via preload e IPC com isolamento de contexto. |
| Portal administrativo | V1.0 | React Web e gRPC-Web por camada de compatibilidade ou proxy. Considerar as limitações de streaming do navegador. |
| Aplicativo móvel | Futuro | Flutter e Dart são candidatos prioritários. A escolha continua pendente. |

Tailwind, shadcn/ui, Zustand, TanStack Query e Recharts continuam como candidatos. A primeira questão trata apenas do compartilhamento de componentes.

Aplicar as [REV-03 a REV-05](REVIEW.md). O servidor revalida permissões por workspace, recurso e ação. O motor financeiro preserva a precisão decimal e os valores liquidados. A interface distingue previsões e simulações de movimentações efetivas. Mudanças financeiras sugeridas pela IA exigem [prévia e confirmação](../adr/ADR-046.md). Preservar as funções determinísticas quando faltar IA externa.

## ARQ-11.01 — O que compartilhar entre o aplicativo desktop e o portal administrativo?

**Pendente de aprovação.** Na [Central de Ajuda e Sugestões](../adr/ADR-235.md), o usuário acompanha seus chamados no desktop e o suporte autorizado responde pelo portal. Ambos precisam exibir protocolo, andamento e histórico, mas têm ações e permissões diferentes.

| Opção | Organização | Consequência |
|---|---|---|
| A · Padrões visuais comuns | Compartilhar cores, tipografia e espaçamento. Cada aplicativo implementa seus componentes. | Maior autonomia para cada interface, mas correções de acessibilidade e comportamento podem precisar ser feitas duas vezes. |
| B · Padrões e componentes comuns | Manter no monorepo uma biblioteca interna de componentes React reutilizáveis, além dos padrões visuais. Cada aplicativo controla suas telas e integrações. | Reduz duplicação, mas exige verificar mudanças da biblioteca nos dois clientes e evitar dependências específicas de uma plataforma. |

### Recomendação para validação

**Opção B.** Começar pelos componentes usados nos dois clientes, como botões, campos, diálogos e indicadores de andamento. Manter navegação, sessão, consultas, permissões, integrações IPC e gRPC-Web em cada aplicativo. A biblioteca recebe apenas os dados de apresentação necessários. O compartilhamento não exige serviço adicional.

No exemplo, o mesmo indicador exibe “Em atendimento” nos dois clientes. O desktop consulta apenas os chamados do autor. O portal usa a fila autorizada do atendente. O [painel de feedback](../adr/ADR-234.md) permanece exclusivo do administrador geral.

**Verificação proposta.** Conferir o indicador em ambos os clientes com teclado e leitor de tela. Verificar que o portal não depende de APIs do Electron e que o desktop não importa operações administrativas. Confirmar a recusa de acesso a chamados de terceiros pelo servidor.

## Pauta proposta

- Organização dos clientes, navegação, acessibilidade, componentes e identidade visual.
- Comunicação, estado, cache, troca de workspace, encerramento de sessão e falhas de conexão.
- [Internacionalização e distribuição do Electron](GAPS.md), incluindo L08 e L10. Coordenar atualização e recuperação com a ARQ-12.
- Apresentação de valores, documentos, fontes, respostas da IA e confirmações financeiras.
- Fluxos administrativos, atendimento e diretriz tecnológica para o cliente móvel futuro.

A implementação aguarda a conclusão da arquitetura e da especificação.
