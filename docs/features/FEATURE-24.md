# FEATURE 24 — ALERTAS PROATIVOS

**V1.0 · escopo funcional aprovado** · v1.18 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-41](../ux/41-gastos-incomuns.md) combina um limite manual por categoria e moeda com comparação histórica opcional, desligada por padrão. Emitir um aviso por compra com os motivos válidos. Sem base comparável, preservar a avaliação manual. Não repetir por parcela ou pagamento de fatura. Usar a [PB-37](../contracts/37-alertas.md) e revalidar permissões antes de exibir qualquer motivo.

A [UX-32](../ux/32-alertas-planejamento.md) permite ativar separadamente avisos preventivos de orçamento, metas e projetos por usuário e espaço. Todos começam desligados. O desvio confirmado independe da preferência preventiva e atualiza a mesma ocorrência com nova revisão, mesmo se a previsão já tiver sido lida. Manter o pré-alerta de saldo negativo independente.

A [UX-21](../ux/21-alertas.md) separa “Para mim neste espaço” de “Só neste computador”. Mostrar o estado da permissão do sistema junto à preferência local. Informar o resultado de cada grupo sem desfazer alterações confirmadas no outro. Preservar a leitura e os demais canais.

**Leitura sincronizada · [PB-37](../contracts/37-alertas.md).** Abrir os detalhes autorizados registra a leitura nos dispositivos do destinatário. Um aviso genérico mantém a pendência. Preservar novos agravamentos e o estado dos demais usuários.

**Cotações públicas · [PB-31](../contracts/31-cotacoes.md).** Excluir cotações pendentes ou defasadas dos alertas. Após liberação, revalidar a elegibilidade do preço e do câmbio.

DIFERENCIAL INTELIGENTE CONFIRMADO.

- [Risco de saldo insuficiente · RN-04.01](../business-rules/04-documentos-automacoes.md). Verificar diariamente os próximos 30 dias. Avisar se o provável ficar negativo e oferecer pré-alerta opcional, desativado por padrão, para déficit exclusivo do pessimista. Avisar uma vez por nível até uma avaliação válida sem déficit nos cenários monitorados. As alterações nos filtros do [resumo de déficits no dashboard](../adr/ADR-243.md) preservam as regras de notificação.
- Vencimentos.
- Orçamentos comprometidos.
- Desvios de metas.
- Desvios de projetos.
- Gastos incomuns.
- Alterações relevantes nas projeções.
- Vencimentos de documentos.
- Recomendações priorizadas.
- Configuração de frequência e canais.
- [Notificações nativas opcionais](../adr/ADR-277.md) em Windows, macOS e Linux com o aplicativo em execução, inclusive minimizado ou [em segundo plano com a janela fechada](../adr/ADR-278.md). Respeitar as permissões do sistema. Omitir assunto, prioridade e dados financeiros mesmo com a privacidade desativada.
- [Proteger os alertas financeiros dentro do desktop](../adr/ADR-276.md) com a privacidade ativa. Mostrar aviso genérico com prioridade em texto. Revalidar o acesso para revelar apenas o alerta escolhido e ocultar os detalhes ao fechar. Preservar frequência, canais e avisos de segurança.
- Feedback sobre relevância.
- Após a reativação do workspace, [retomar alertas agendados mediante confirmação](../adr/ADR-213.md), sem enviar alertas acumulados automaticamente. Revalidar permissões e destinatários antes do envio.

**[Questão 15 aprovada · 30/12/2026](PENDING.md).** Permitir ativar ou desativar o resumo semanal ou mensal por usuário e espaço no aplicativo. Agrupar tendências, desvios e vencimentos sem repetir avisos sem novidade. Alertas urgentes seguem independentes. Revalidar permissões antes de gerar, entregar e exibir o resumo.

A [UX-31](../ux/31-alertas-cripto.md) avalia a última referência válida ao ativar ou alterar a condição de preço, sem nova consulta externa. Incluir igualdade no limite superior ou inferior. Emitir uma vez e só rearmar após referência válida fora da condição. Dados ausentes, pendentes ou defasados não disparam nem rearmam o alerta. Aplicar a [PB-37](../contracts/37-alertas.md) e revalidar o acesso à carteira.

**[Questão 16 aprovada · 30/12/2026](PENDING.md).** Oferecer alertas opcionais por [criptoativo](FEATURE-32.md), moeda e limite superior ou inferior. Avaliar cada nova cotação válida, ignorar dados ausentes ou defasados e não repetir o aviso enquanto a condição persistir. Revalidar o acesso à carteira antes da entrega.

**[Questão 17 aprovada · 30/12/2026](PENDING.md).** Aceitar cadastro manual e [sugestões de prazos documentais](FEATURE-28.md). Permitir escolher a antecedência por evento e agendar apenas os lembretes confirmados. Revalidar o acesso ao documento antes de notificar. Não executar pagamentos ou renovações.

Na [UX-39](../ux/39-lembretes-documentais.md), diante de evidências autorizadas de datas divergentes para o mesmo evento, suspender apenas o envio afetado e emitir um aviso privado de revisão. Oferecer manter a data, alterá-la ou cancelar o lembrete, sem pré-seleção. Preservar os demais eventos. Aplicar a [PB-34](../contracts/34-revisao-documental.md) às evidências e a [PB-37](../contracts/37-alertas.md) à agenda.

[Catálogo](INDEX.md)
