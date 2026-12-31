# PB-37 — Leitura de alertas financeiros em vários dispositivos

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [PB-19](19-reconexao.md) separa recuperação de notificações e leitura. O [ADR-277](../adr/ADR-277.md) mantém a ativação de avisos nativos por usuário e dispositivo. O [ADR-276](../adr/ADR-276.md) protege os detalhes dentro do aplicativo. Falta definir se a leitura de um alerta financeiro em um computador dispensa avisos pendentes do mesmo alerta em outro.

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Leitura por dispositivo | Cada computador mantém sua própria pendência. | Facilita a conferência separada, mas o usuário pode receber novamente um alerta já lido. |
| B · Leitura sincronizada | Registrar no servidor a leitura pelo destinatário e suprimir avisos ainda não enviados da mesma revisão nos outros dispositivos. | Reduz repetições. Exige consultar a versão vigente antes da entrega e distinguir uma atualização relevante. |

## Decisão aprovada · 30/12/2026

**Opção B.** Se o usuário abrir os detalhes de um alerta no notebook, o computador de mesa conectado deve atualizar a lista e dispensar o aviso pendente daquela revisão. Uma notificação já entregue ao sistema operacional pode continuar visível. Ao reconectar, recuperar o estado atual antes de exibir novidades.

- Registrar a leitura somente quando o usuário visualizar os detalhes autorizados. Receber um evento, visualizar o aviso genérico ou abrir a lista com valores ocultos mantém a pendência.
- Preservar preferências por dispositivo, escolhas de outros usuários e separação entre workspaces. Suporte, sugestões e avisos de segurança conservam seus fluxos próprios.
- Uma nova ocorrência ou agravamento previsto na [RN-04.01](../business-rules/04-documentos-automacoes.md) conserva direito a aviso. Uma repetição técnica não reabre a pendência. Ler um alerta não resolve a condição financeira.

### Contrato aprovado

Chamadas unárias de Automation para o desktop autenticado. Derivar a identidade da sessão. Revalidar destinatário, workspace e recursos pelos contratos de origem em cada consulta, gravação e entrega.

- GetFinancialAlertState recebe 1 · workspace_id e 2 · alert_id strings UUID obrigatórias. Retornar 1 · revision int64 positiva, 2 · read_revision int64 opcional e 3 · relevant bool obrigatório. Verificar a relevância conforme o [ADR-163](../adr/ADR-163.md) antes de emitir avisos. Se o estado não puder ser validado, adiar a entrega.
- MarkFinancialAlertRead recebe 1 · workspace_id e 2 · alert_id strings UUID, 3 · viewed_revision int64 positiva e 4 · intent_key string obrigatórios. Aceitar somente revisão existente e autorizada. Avançar a leitura até a versão vista sem retroceder nem alcançar uma atualização posterior. Retornar o estado atual. Tornar repetições idempotentes e bloquear acesso revogado sem revelar conteúdo.
- Propagar a mudança aos clientes autorizados pela recuperação da PB-19. Separar a posição do fluxo da revisão de conteúdo. Antes do envio nativo, conferir também sessão, preferência local, permissão do sistema e ausência de leitura registrada para a revisão.

### Preferências de alertas e resumos · [UX-21](../ux/21-alertas.md)

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetFinancialAlertPreferences | 1 · workspace_id string UUID | Automation deriva o usuário da sessão, revalida o espaço e devolve FinancialAlertPreferences. |
| FinancialAlertPreferences | 1 · version int64 positiva, 2 · risk_enabled bool, 3 · preventive_enabled bool, 4 · digest enum | Informar o estado efetivo. Resumo OFF, WEEKLY ou MONTHLY. Pré-alerta desativado inicialmente. |
| UpdateFinancialAlertPreferences | 1 · workspace_id string UUID, 2 · expected_version int64 positiva, 3 · intent_key string, 4 · risk_enabled bool, 5 · preventive_enabled bool e 6 · digest enum opcionais | Exigir ao menos uma alteração explícita. Distinguir falso de campo omitido. Retornar a configuração confirmada. |

Revalidar permissões ao gravar, avaliar, entregar e exibir. Aplicar a [RN-04.01](../business-rules/04-documentos-automacoes.md) com horizonte diário de 30 dias. O pré-alerta só se aplica com o alerta de risco habilitado e déficit exclusivo do pessimista em projeções válidas. Preservar os avisos urgentes independentemente do resumo. Repetições seguem a [PB-01](01-gravacoes.md). Em conflito, renovar a consulta sem sobrescrever alterações concorrentes.

No desktop, manter a escolha de notificações financeiras por usuário e dispositivo, inicialmente desativada. Distinguir preferência salva de permissão efetiva. Se o sistema bloquear a entrega, informar “Notificações bloqueadas neste computador” e oferecer orientação para as configurações locais. Não reenviar a alteração do espaço nem marcar alertas como lidos. Em falha parcial, repetir somente o grupo que falhou. Se a resposta do servidor se perder, verificar a intenção antes de repetir. Descartar respostas tardias ao trocar de espaço.

### Persistência e verificações previstas

Em automation.financial_alert_preferences, usar chave composta por workspace_id e user_id UUID, version BIGINT positiva, risk_enabled e preventive_enabled BOOLEAN, digest TEXT restrito às três opções e updated_at TIMESTAMPTZ. Gravar a versão e a intenção atomicamente. A preferência local e a permissão do sistema não integram esta tabela.

Em automation.financial_alert_reads, usar chave composta por workspace_id, user_id e alert_id UUID, read_revision BIGINT positiva e read_at TIMESTAMPTZ obrigatório. Atualizar a revisão de forma monotônica e vincular a retenção ao alerta. Não copiar valores ou descrições para o registro de leitura.

Verificar que abrir uma lista com valores ocultos mantém o alerta pendente. Ler a revisão 2 e depois receber novamente a leitura da revisão 1. Preservar a revisão 2 e o instante da primeira leitura dessa revisão, sem alterar o estado de outro destinatário.

Abrir a revisão 1 no notebook e reconectar o segundo computador. Conferir que ele mantém o histórico sem emitir novo aviso da revisão 1. Entregar uma leitura atrasada da revisão 1 após um agravamento na revisão 2 e verificar que a revisão 2 continua pendente. Revogar acesso antes da entrega e verificar a supressão do aviso.

Na UX-21, salvar o resumo semanal com notificações bloqueadas em um computador. Conferir o mesmo resumo no segundo computador e a preferência local independente. Simular falha de gravação no servidor após alteração local, troca de espaço, revogação e conta de outro usuário no mesmo dispositivo.
