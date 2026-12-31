# PB-37 — Leitura de alertas financeiros em vários dispositivos

**Opção B aprovada** · v1.7 · 31/12/2026 · [Etapa 8](INDEX.md)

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
| FinancialAlertPreferences | 1 · version int64 positiva, 2 · risk_enabled bool, 3 · preventive_enabled bool, 4 · digest enum, 5 · budget_warning bool, 6 · goal_warning bool e 7 · project_warning bool | Informar o estado efetivo. Resumo OFF, WEEKLY ou MONTHLY. Pré-alerta desativado inicialmente. |
| UpdateFinancialAlertPreferences | 1 · workspace_id string UUID, 2 · expected_version int64 positiva, 3 · intent_key string, 4 · risk_enabled bool, 5 · preventive_enabled bool, 6 · digest enum, 7 · budget_warning bool, 8 · goal_warning bool e 9 · project_warning bool opcionais | Exigir ao menos uma alteração explícita. Distinguir falso de campo omitido. Retornar a configuração confirmada. |

Revalidar permissões ao gravar, avaliar, entregar e exibir. Aplicar a [RN-04.01](../business-rules/04-documentos-automacoes.md) com horizonte diário de 30 dias. O pré-alerta só se aplica com o alerta de risco habilitado e déficit exclusivo do pessimista em projeções válidas. Preservar os avisos urgentes independentemente do resumo. Repetições seguem a [PB-01](01-gravacoes.md). Em conflito, renovar a consulta sem sobrescrever alterações concorrentes.

No desktop, manter a escolha de notificações financeiras por usuário e dispositivo, inicialmente desativada. Distinguir preferência salva de permissão efetiva. Se o sistema bloquear a entrega, informar “Notificações bloqueadas neste computador” e oferecer orientação para as configurações locais. Não reenviar a alteração do espaço nem marcar alertas como lidos. Em falha parcial, repetir somente o grupo que falhou. Se a resposta do servidor se perder, verificar a intenção antes de repetir. Descartar respostas tardias ao trocar de espaço.

### Planejamento · [UX-32](../ux/32-alertas-planejamento.md) aprovada em 31/12/2026

Os três controles preventivos são independentes por usuário e espaço. Ausência na atualização preserva o valor anterior. Desligar um controle suprime entregas preventivas pendentes daquele tipo. Preservar desvios confirmados, o resumo e o pré-alerta de saldo negativo.

Planning calcula as comparações do cenário provável e dos fatos separadamente com dados autorizados do motor financeiro. Usar a moeda, a versão e o período do plano. Orçamento de categoria e projeto exigem excesso estrito. Meta exige valor abaixo do alvo, confirmado somente ao término do prazo no fuso financeiro do espaço. Sem limite ou alvo, não inferir desvio. Excluir simulações e impedir dupla contagem de compromissos liquidados.

Automation reavalia após alterações relevantes e passagem de prazo. Conferir as permissões de espaço e recurso ao avaliar, entregar e abrir. Recarregar a base vigente em caso de evento atrasado. Processar fatos disponíveis mesmo sem previsão. Uma ausência de dados não encerra a ocorrência. Adiar entregas cuja relevância não possa ser verificada.

| Situação | Resultado |
|---|---|
| Risco provável com preferência ativa e sem desvio confirmado | Abrir “Risco previsto” com o valor projetado. |
| Desvio confirmado sem aviso anterior | Abrir “Desvio confirmado” com o valor efetivo, inclusive com os três controles desligados. |
| Desvio confirmado após previsão | Manter alert_id e incrementar revision. Substituir a entrega pendente da previsão. A leitura anterior não cobre a nova revisão. |
| Mesma condição persistente | Não duplicar a notificação. A confirmação prevalece quando coexistirem risco e desvio. |
| Normalização comprovada | Encerrar a ocorrência e suprimir avisos pendentes. Uma nova ocorrência recebe outro alert_id. |

Na [UX-43](../ux/43-encerramento-projetos.md), conferir o estado do projeto antes de entregar acompanhamentos de atividades, inclusive tarefas já enfileiradas. Suprimir esses acompanhamentos após a conclusão. Manter avisos financeiros ainda pertinentes e autorizados, inclusive vencimentos de parcelas. Não encerrar o alerta de uma meta independente apenas pela conclusão do projeto.

### Alertas de preço · [UX-31](../ux/31-alertas-cripto.md) aprovada em 31/12/2026

Automation deriva o destinatário da sessão. Validar vínculo, carteira, ativo inequívoco e rede aplicável na gravação e a cada avaliação, entrega e consulta. Não expor preços privados de outro espaço. Campos obrigatórios salvo indicação em contrário.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| SaveCryptoPriceRule | 1 · workspace_id, 2 · wallet_id e 3 · asset_id strings UUID, 4 · currency string, 5 · direction enum AT_OR_ABOVE ou AT_OR_BELOW, 6 · threshold string decimal positiva, 7 · enabled bool com presença, 8 · intent_key string, 9 · rule_id string UUID e 10 · expected_version int64 positiva apenas na edição | Validar [precisão](../data-model/06-precisao.md) e versão. Aplicar a [PB-01](01-gravacoes.md). Retornar CryptoPriceRuleState. |
| GetCryptoPriceRuleState | 1 · workspace_id e 2 · rule_id strings UUID | Restringir ao destinatário autorizado. Consultar sem criar ocorrência ou registrar leitura. |
| CryptoPriceRuleState | 1 · rule_id string UUID, 2 · version int64 positiva, 3 · status enum DISABLED, WAITING, OUTSIDE ou REACHED, 4 · alert_id string UUID opcional | Referenciar a ocorrência vigente somente quando relevante. A resposta genérica não revela valores nem marca leitura. |

Ao criar uma regra habilitada, reativá-la explicitamente ou mudar sua condição, consultar a referência elegível de Financial já disponível. Não chamar o provedor. Financial compara o preço na moeda da regra, com igualdade incluída, e identifica as versões de preço e câmbio. Excluir referências pendentes, defasadas ou admitidas apenas por tolerância patrimonial. Sem referência elegível, retornar WAITING sem inventar preço. Uma falha técnica de avaliação exige retomada da mesma intenção.

Serializar a avaliação inicial e os eventos de atualização por regra. Revalidar a versão e recuperar o estado vigente antes de aplicar o resultado. Descartar versões superadas, referências anteriores e repetições. Após a ativação, conferir se houve atualização durante a gravação para não perder uma coleta concorrente. Ausência de dado preserva a última comparação válida, mesmo quando a tela volta a WAITING.

| Última comparação válida | Nova comparação válida | Efeito |
|---|---|---|
| Nenhuma ou fora | Atingiu | Gerar uma ocorrência com novo alert_id. Na ativação, informar que o limite já foi atingido na última cotação. |
| Atingiu | Atingiu | Manter a ocorrência sem novo aviso. |
| Qualquer | Fora | Encerrar a relevância da ocorrência anterior e permitir novo aviso quando atingir novamente. |

Não reiniciar a comparação por leitura, repetição da gravação ou edição sem mudança efetiva. Desativar invalida entregas pendentes. Reativação explícita ou mudança efetiva da condição inicia nova avaliação, sem reproduzir o histórico. Ao abrir detalhes autorizados, apresentar fonte, preço, moeda e instante da referência. Aplicar a leitura sincronizada apenas à revisão exibida e preservar a [privacidade](../adr/ADR-276.md).

### Persistência e verificações previstas

Em automation.crypto_price_rules, chave por workspace_id e rule_id UUID. Exigir user_id, wallet_id e asset_id UUID, currency TEXT, direction TEXT controlada, threshold NUMERIC positivo, enabled BOOLEAN, version BIGINT positiva e status TEXT controlado. Manter condition_version BIGINT positiva e entry_sequence BIGINT iniciada em zero por versão da condição. Permitir valor nulo para a última comparação válida, seu instante TIMESTAMPTZ e referências versionadas de preço e câmbio quando aplicáveis. Indexar regras habilitadas por ativo e moeda e consultas por espaço e destinatário.

Em automation.crypto_price_occurrences, usar chave única por espaço, regra, versão da condição e sequência de entrada BIGINT positiva. Vincular alert_id UUID único, referências da avaliação e instante de criação TIMESTAMPTZ. Atualizar comparação, sequência, ocorrência e evento de saída na mesma transação. Vincular retenção à finalidade do alerta e descartar entregas obsoletas. Verificar ativação e coleta concorrentes, igualdade em ambas as direções, leitura em dois dispositivos, perda de acesso e atualização fora de ordem.

Em automation.financial_alert_preferences, usar chave composta por workspace_id e user_id UUID, version BIGINT positiva, risk_enabled e preventive_enabled BOOLEAN, digest TEXT restrito às três opções, budget_warning, goal_warning e project_warning BOOLEAN obrigatórios com padrão falso e updated_at TIMESTAMPTZ. Gravar a versão e a intenção atomicamente. A preferência local e a permissão do sistema não integram esta tabela.

Em automation.planning_alert_occurrences, usar alert_id UUID primário, workspace_id, user_id e resource_id UUID obrigatórios, condição e período de referência obrigatórios, estado previsto ou confirmado, revisão e versão do plano BIGINT positivas, abertura TIMESTAMPTZ obrigatória e encerramento TIMESTAMPTZ opcional. Identificar a categoria no recurso orçamentário. Manter chave única parcial por espaço, usuário, recurso, condição e período enquanto aberta. O estado previsto ou confirmado não faz parte dessa chave. Vincular o descarte à retenção do alerta. Registrar a revisão e a saída atomicamente.

Verificar previsão lida na revisão 1, confirmação na revisão 2 e leitura tardia da revisão 1. Repetir o evento de confirmação sem gerar revisão 3. Conferir limites iguais, término de prazo, normalização, perda de acesso e ativação de apenas um controle em outro espaço.

Em automation.financial_alert_reads, usar chave composta por workspace_id, user_id e alert_id UUID, read_revision BIGINT positiva e read_at TIMESTAMPTZ obrigatório. Atualizar a revisão de forma monotônica e vincular a retenção ao alerta. Não copiar valores ou descrições para o registro de leitura.

Verificar que abrir uma lista com valores ocultos mantém o alerta pendente. Ler a revisão 2 e depois receber novamente a leitura da revisão 1. Preservar a revisão 2 e o instante da primeira leitura dessa revisão, sem alterar o estado de outro destinatário.

Abrir a revisão 1 no notebook e reconectar o segundo computador. Conferir que ele mantém o histórico sem emitir novo aviso da revisão 1. Entregar uma leitura atrasada da revisão 1 após um agravamento na revisão 2 e verificar que a revisão 2 continua pendente. Revogar acesso antes da entrega e verificar a supressão do aviso.

Na UX-21, salvar o resumo semanal com notificações bloqueadas em um computador. Conferir o mesmo resumo no segundo computador e a preferência local independente. Simular falha de gravação no servidor após alteração local, troca de espaço, revogação e conta de outro usuário no mesmo dispositivo.

### Lembretes documentais · [UX-39](../ux/39-lembretes-documentais.md) aprovada em 31/12/2026

Automation deriva o usuário da sessão e restringe cada operação ao espaço, destinatário e lembrete autorizados. Revalidar as evidências pela [PB-34](34-revisao-documental.md) ao avaliar, abrir, confirmar e entregar. Usar [WriteContext](06-operacoes.md) e [PB-01](01-gravacoes.md) para comandos repetidos. Campos obrigatórios salvo indicação contrária.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| CreateDocumentReminder | 1 · context WriteContext, 2 · document_id e 3 · event_id strings UUID, 4 · evidence_revision int64 positiva, 5 · event_date CivilDate, 6 · lead_days uint32 | Exigir escolha e confirmação explícitas do evento, data e antecedência. Devolver ReminderState. |
| GetReminderReview | 1 · workspace_id e 2 · reminder_id strings UUID | Retornar 1 · state ReminderState, 2 · evidence_revision int64 e 3 · sources da PB-34. Não confirmar pela leitura. |
| ReminderState | 1 · reminder_id string UUID, 2 · version int64 positiva, 3 · status enum, 4 · confirmed_date CivilDate, 5 · lead_days uint32, 6 · next_delivery Timestamp opcional | Distinguir ativo, em revisão, cancelado e entregue. Indicar a data anterior como questionada durante a revisão. |
| ResolveReminderReview | 1 · context WriteContext, 2 · reminder_id string UUID, 3 · expected_version e 4 · evidence_revision int64 positivas, 5 · action enum, 6 · new_date CivilDate opcional, 7 · lead_days uint32 opcional, 8 · delivery_at Timestamp opcional | KEEP conserva a data, CHANGE exige nova data e CANCEL elimina a entrega futura. Retornar ReminderState. |

- Ao detectar divergência, preservar a data confirmada, invalidar o envio antigo e gravar a revisão e o evento de aviso em uma transação. Manter uma revisão aberta por lembrete. Uma nova evidência relevante substitui a revisão aberta, encerrando a anterior. Uma repetição técnica não produz outro aviso. Não interferir em eventos independentes ou em lembretes manuais sem vínculo documental.
- Usar aviso genérico e privado, respeitando os canais habilitados. Antes de enviar, validar novamente a versão do agendamento, as fontes e as permissões. Em caso de revogação, suprimir avisos e retirar detalhes protegidos. Não usar uma data de conflito como vencimento confirmado. A leitura do aviso não resolve a divergência.
- Antes da confirmação, mostrar o resultado no fuso do espaço. Se a antecedência já passou, exigir escolha explícita de entrega ainda válida ou cancelamento. Não disparar aviso atrasado automaticamente. Revalidar versão e evidência no comando. Se mudarem, manter a suspensão e renovar a revisão. Confirmar decisão, nova versão, intenção e atualização das tarefas atomicamente. Não executar pagamentos ou renovações.
- Em automation.document_reminders, manter id, workspace_id, user_id, document_id e event_id UUID, data confirmada DATE, antecedência INTEGER não negativa, fuso TEXT, versão BIGINT positiva, estado e próxima entrega TIMESTAMPTZ opcional. Em automation.reminder_reviews, registrar espaço, destinatário e lembrete UUID, revisão da evidência e versão do lembrete BIGINT positivas, abertura e encerramento opcional TIMESTAMPTZ e decisão opcional. Garantir unicidade por espaço, destinatário, lembrete e revisão da evidência. Indexar entregas ativas e restringir a uma revisão aberta por lembrete. Manter apenas referências às fontes, com descarte por finalidade.
- Testar aditivo com renovação em 15 de junho, antecedência de dez dias e reajuste independente em setembro. Repetir o evento, entregar tarefa antiga, revogar acesso e simular mudança de evidência durante a confirmação. Verificar ausência de duplicação e preservação do reajuste.

### Gastos incomuns · [UX-41](../ux/41-gastos-incomuns.md) aprovada em 31/12/2026

Automation deriva o destinatário da sessão e valida o acesso ao espaço e à categoria. Os limites individuais comparam uma compra reconhecida. Não confundir com o total do período da UX-32.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetUnusualSpendRule | 1 · workspace_id e 2 · category_id strings UUID, 3 · currency string | Consultar a regra pessoal. Sem configuração, retornar versão zero, limite ausente e comparação desligada. |
| UnusualSpendRule | 1 · version int64, 2 · manual_limit Money opcional, 3 · history_enabled bool, 4 · history_status enum | Identificar comparação desligada, indisponível, sem base ou disponível. Não revelar exclusões nem dados de terceiros. |
| UpdateUnusualSpendRule | 1 · context WriteContext, 2 · category_id string UUID, 3 · currency string, 4 · expected_version int64, 5 · manual_limit Money ou 6 · clear_limit bool verdadeiro em seleção exclusiva opcional, 7 · history_enabled bool opcional | Exigir mudança explícita. Omissão preserva a escolha. Limite positivo na moeda indicada. Confirmar versão e intenção atomicamente conforme a [PB-01](01-gravacoes.md). Devolver UnusualSpendRule. |

1. Financial identifica a compra pela operação de origem, sem duplicar importações ou parcelas. Excluir transferências próprias, previsões, simulações e pagamentos da fatura. O motivo manual exige valor estritamente superior ao limite configurado e acesso vigente à despesa. A ausência de histórico não impede esse teste.
2. Para comparação habilitada, Analytics verifica a elegibilidade da compra avaliada e seleciona somente compras anteriores distintas do mesmo usuário, espaço, categoria, moeda e contexto. Excluir a própria compra, evidências retiradas ou suspensas e padrões descartados ou bloqueados conforme a [PB-36](36-aprendizado.md). Para compras compartilhadas exigir inclusão explícita e [parte individual confirmada](../adr/ADR-111.md). Não imputar valor zero. Revalidar também as dependências indiretas.
3. Financial ordena os valores elegíveis e usa o central ou a média exata dos dois centrais. Para a comparação histórica, exigir mediana positiva, amostra suficiente e excesso relevante tanto em valor quanto em proporção, sem arredondar para exibição antes do teste. Sem parâmetros validados ou base confiável, omitir apenas esse motivo. Versionar janela, amostra mínima e limites antes da ativação. Não enviar dados financeiros a modelos externos.
4. Consolidar os motivos por compra em uma ocorrência. Gravar a ocorrência e a saída atomicamente. Revalidar regra, leitura, autorização e relevância na entrega e na abertura. Se o histórico perder autorização, retirar sua justificativa e preservar somente o motivo manual ainda válido. Se não restar motivo autorizado, suprimir o aviso. Não gerar segundo aviso por reprocessamento. Mostrar apenas detalhes autorizados após revelação. Nenhuma alteração financeira é executada.

Em automation.unusual_spend_rules, chave por workspace_id, user_id e category_id UUID e currency TEXT. Guardar manual_limit NUMERIC positivo opcional, history_enabled BOOLEAN inicialmente falso, version BIGINT positiva e updated_at TIMESTAMPTZ. Em automation.unusual_spend_alerts, garantir unicidade por espaço, destinatário e purchase_id UUID estável. Guardar alert_id UUID único, revisão e versão da regra BIGINT positivas, motivos codificados e referência versionada à avaliação histórica quando aplicável. Preservar a leitura da PB-37 e o descarte por finalidade.

Verificar igualdade com o limite manual, critérios simultâneos, amostra insuficiente, retirada de uma fonte entre cálculo e entrega e reimportação da mesma compra. Conferir que um aviso nunca classifica a compra como fraude comprovada.
