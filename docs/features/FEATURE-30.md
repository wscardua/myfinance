# FEATURE 30 — USUÁRIOS E ESPAÇOS FINANCEIROS

**V1.0 · escopo preliminar** · v1.116 · 27/12/2026 · [Índice](../INDEX.md)

- Autocadastro.
- [Internacionalização](../adr/ADR-281.md) com interface somente em português brasileiro na V1.0. Compartilhar catálogo de textos, erros, rótulos acessíveis e formatação de datas, números, moedas e criptoativos entre desktop e portal.
- [Escolher o formato regional](../adr/ADR-282.md) entre Brasil (padrão) e Estados Unidos, com exemplos antes da alteração. Preservar idioma, moedas, precisão, fuso financeiro e formatos de exportação.
- [Esclarecer números ambíguos](../adr/ADR-283.md) digitados ou colados. Exibir as duas leituras válidas distintas com a unidade, sem pré-seleção, e bloquear o salvamento até a escolha. Preservar a validação decimal no servidor.
- [Esclarecer datas ambíguas](../adr/ADR-284.md) digitadas ou coladas. Mostrar as duas datas válidas distintas com o mês por extenso, sem pré-seleção, e bloquear o salvamento até a escolha. Dispensar nova escolha para datas inequívocas ou selecionadas no calendário. Validar a data civil no servidor.
- Autenticação.
- [Troca de e-mail de acesso](../adr/ADR-198.md) com sessão válida, senha atual e confirmações separadas no endereço atual e no novo. Preservar o endereço anterior para login e recuperação enquanto houver pendência ou se a solicitação expirar ou for cancelada.
- [Código de recuperação de uso único](../adr/ADR-199.md) emitido após verificação do e-mail cadastrado. Em caso de perda da caixa anterior, exigir a senha atual, o código e a confirmação do novo endereço. Limitar tentativas, invalidar o código usado, fornecer um substituto e avisar o endereço anterior sem incluir códigos.
- [E-mail alternativo opcional](../adr/ADR-200.md) cadastrado previamente com confirmação dos dois endereços. Na falta da caixa principal e do código guardado, exigir sessão válida, senha atual, código temporário enviado ao alternativo e confirmação do novo endereço principal.
- [Substituição ou remoção do alternativo](../adr/ADR-201.md) com sessão válida, senha atual e confirmação pelo principal. Verificar o novo alternativo antes de ativá-lo. Avisar o principal e o alternativo anterior, invalidar os códigos temporários enviados à caixa retirada e preservar o código guardado.
- [Recuperação de senha](../adr/ADR-195.md) com encerramento de todas as sessões anteriores e novo login em cada dispositivo após a redefinição bem-sucedida. O pedido inicial não encerra sessões.
- [Troca voluntária de senha](../adr/ADR-196.md) com confirmação da senha atual. Invalidar todas as sessões anteriores e criar uma nova apenas no cliente que concluiu a troca. Se a emissão falhar, exigir novo login.
- [Avisos privados de mudança de senha](../adr/ADR-197.md) por e-mail verificado e no aplicativo após troca ou recuperação concluída. Mostrar tipo, data, horário e orientações para mudanças não reconhecidas. Oferecer acesso à central de segurança no aplicativo em sessão válida.
- [Central de sessões ativas](../adr/ADR-193.md) com destaque para a atual, aplicativo, dispositivo quando identificável e última atividade. Permitir sair, encerrar outra sessão ou encerrar todas as demais. O servidor limita a gestão às sessões do próprio usuário e impede novos acessos e renovações das sessões encerradas.
- [Interrupção ativa dos fluxos da sessão encerrada](../adr/ADR-194.md) com revalidação antes de cada envio. Preservar as sessões que permanecerem válidas e as tarefas persistentes já aceitas que continuem autorizadas.
- Perfil.
- Preferências.
  - Aparência no desktop. Oferecer [Claro, Escuro e Sistema](../adr/ADR-238.md). Seguir o sistema operacional por padrão e preservar escolhas manuais até nova seleção.
  - [Sincronizar o modo por usuário e aplicativo](../adr/ADR-239.md) no servidor após autenticação. Trocar de workspace preserva a preferência. Trocar de conta não transfere a escolha anterior.
- [Central de Ajuda e Sugestões](../adr/ADR-235.md) integrada ao aplicativo, com [canais independentes do feedback](../adr/ADR-234.md) e sem envio automático de histórico privado.
  - **Sugerir melhoria** permite enviar título e descrição ao administrador geral e acompanhar a [avaliação em “Minhas solicitações”](../adr/ADR-310.md). Mostrar ao autor as mensagens destinadas a ele e a situação atual entre Recebida, Em análise, Planejada, Em desenvolvimento, Implementada e Não priorizada. O planejamento não garante prazo.
  - **Solicitar suporte** permite abrir um chamado e trocar mensagens com a equipe autorizada. A partir do aviso de versão retirada, abrir um [rascunho local](../adr/ADR-307.md) com versão, sistema e arquitetura editáveis e removíveis. Enviar somente após confirmação explícita.
  - **Minhas solicitações** reúne protocolo, histórico e andamento apenas dos próprios envios. Destacar os chamados com [respostas do suporte não lidas](../adr/ADR-308.md) e exibir um indicador na Central sem expor assunto ou conteúdo. Registrar a leitura quando o autor visualizar a resposta. Validar a autoria no servidor a cada consulta, resposta ou registro de leitura.
- Criação de workspaces.
- Na [navegação do desktop](../adr/ADR-245.md), manter o workspace ativo visível no cabeçalho e exibir na barra lateral esquerda recolhível os destinos permitidos [agrupados por tarefa](../adr/ADR-246.md). Revalidar a autorização no servidor.
- [Ocultar ou mostrar valores](../adr/ADR-265.md) pelo cabeçalho do desktop, com acesso por teclado. Manter a ocultação nas consultas estruturadas durante a navegação, inclusive para leitores de tela.
- [Mostrar mensagem](../adr/ADR-274.md) por clique ou teclado com a privacidade ativa. Manter o restante da conversa protegido e ocultar novamente o conteúdo ao sair.
- [Revisar apenas a proposta selecionada](../adr/ADR-275.md) com a privacidade ativa. Permitir cancelar sem revelar detalhes. Exigir a prévia completa e atual aberta para confirmar e nova confirmação se os efeitos mudarem.
- [Ver alerta](../adr/ADR-276.md) com a privacidade ativa. Informar apenas a prioridade do alerta financeiro, inclusive para leitores de tela. Revalidar o acesso antes de exibir detalhes e ocultá-los ao fechar. Manter os avisos de segurança independentes.
- [Ativar notificações financeiras nativas](../adr/ADR-277.md) por usuário e dispositivo, desativadas por padrão. Ao abrir o aplicativo pelo aviso genérico, revalidar a sessão e as permissões antes de consultar o alerta.
- [Ativar notificações nativas de respostas do suporte](../adr/ADR-309.md) separadamente por usuário e dispositivo, desativadas por padrão. Respeitar a permissão do sistema. Com o aplicativo em execução, exibir aviso genérico e revalidar sessão e autoria no servidor antes do envio e da abertura direta do chamado.
- [Continuar executando em segundo plano ao fechar a janela](../adr/ADR-278.md) somente por escolha local, independente das notificações. Encerrar por padrão e sempre que faltar controle acessível para abrir e encerrar o aplicativo.
- [Verificar atualizações do desktop](../adr/ADR-294.md) ao iniciar, periodicamente e por ação manual nas configurações. Informar a versão disponível e suas notas ou uma falha de consulta sem interromper o trabalho.
- [Baixar atualizações em segundo plano](../adr/ADR-295.md) por ação manual ou automação por dispositivo, desativada por padrão. Exibir progresso e tamanho quando conhecido, permitir cancelar e preservar o trabalho. Concluir o download não autoriza instalação ou reinício.
- [Instalar atualizações opcionais](../adr/ADR-296.md) por escolha explícita, agora com reinício ou ao encerrar o aplicativo. Permitir adiar e cancelar o agendamento. Proteger o trabalho em andamento. Minimizar ou manter o aplicativo em segundo plano não inicia a instalação.
- [Guiar a revisão de pendências](../adr/ADR-297.md) com acesso a cada item e nova verificação antes da instalação. Preservar formulários e envios locais. Consultar operações incertas sem reenviá-las e permitir que tarefas independentes confirmadas pelo servidor continuem.
- [Exigir atualização conforme o risco](../adr/ADR-298.md). Informar motivo e prazo restante. O servidor bloqueia novas operações ao vencer o prazo ou imediatamente em caso crítico. Manter a atualização acessível e preservar pendências sem forçar reinício.
- [Recuperar instalações incompletas](../adr/ADR-299.md) mesmo quando o aplicativo não abrir. Preservar dados e configurações, permitir nova tentativa sem ciclos e restaurar apenas uma versão validada, compatível e permitida. Orientar a reinstalação manual se necessário.
- [Sugerir o instalador](../adr/ADR-300.md) na página oficial quando a identificação for confiável. Manter a escolha manual e orientar em caso de dúvida. Mostrar sistema, arquitetura, versão, tamanho e notas da versão. Aguardar ação do usuário para baixar.
- [Distribuir o desktop na V1.0](../adr/ADR-301.md) para Windows x64 e ARM64, macOS Intel e Apple Silicon e Linux x64. Validar cada pacote antes da publicação.
- [Publicar a matriz de compatibilidade por lançamento](../adr/ADR-302.md) e manter o histórico. Verificar a compatibilidade antes de oferecer atualizações e impedir instalações incompatíveis.
- [Avisar por etapas sobre o fim de suporte](../adr/ADR-303.md) aos usuários afetados. Mostrar data e alternativas de migração, permitir dispensar cada aviso e manter os detalhes nas configurações. A retirada de suporte por si só não bloqueia o aplicativo.
- [Distribuir atualizações opcionais por etapas](../adr/ADR-304.md) no aplicativo. Acompanhar falhas de instalação e inicialização por sistema e arquitetura. Permitir pausar a expansão e retirar versões problemáticas, preservando a escolha de quando instalar.
- [Confirmar a liberação com o servidor](../adr/ADR-305.md) antes de instalar agora ou ao encerrar. Se a versão foi retirada, impedir a instalação, cancelar o agendamento e avisar o usuário. Se a consulta falhar, adiar sem cancelar o agendamento nem impedir a saída.
- [Avisar quem já instalou uma versão retirada](../adr/ADR-306.md) no aplicativo e nas configurações. Informar impactos conhecidos, orientações temporárias e disponibilidade da correção. Preservar o trabalho sem reversão automática. O servidor decide o bloqueio conforme o risco.
- [A cada abertura do desktop](../adr/ADR-266.md), iniciar com valores ocultos até a escolha de “Mostrar valores”. Preservar a escolha ao reconectar na mesma sessão.
- [Reabrir a janela com a privacidade ativa](../adr/ADR-279.md) após fechá-la e manter o aplicativo em segundo plano. Se a sessão expirou, exigir nova autenticação antes de consultar dados.
- [Restabelecer a privacidade ao restaurar a janela minimizada](../adr/ADR-280.md). Preservar a escolha ao alternar o foco sem minimizar e exigir nova autenticação se a sessão expirou.
- [A cada troca de workspace](../adr/ADR-267.md), ocultar os valores antes de exibir ou anunciar o destino. Ao cancelar a troca, manter a visibilidade da origem.
- [Mostrar valores neste formulário](../adr/ADR-268.md) sem alterar a ocultação global. Proteger também a leitura por tecnologias assistivas e encerrar a exibição local ao fechar o formulário.
- [Ocultar descrições e observações de lançamentos](../adr/ADR-269.md) com a privacidade ativa em consultas e formulários. Revelar apenas o campo escolhido por clique ou teclado, independentemente dos valores. Encerrar a exibição ao sair da tela ou fechar o formulário.
- [Proteger a lista de anexos](../adr/ADR-270.md) com rótulos genéricos e sem prévias quando a privacidade estiver ativa. Listar e contar apenas documentos autorizados. Permitir revelar cada nome sem abrir o arquivo e ocultá-lo ao sair da tela ou fechar o formulário.
- Com a privacidade ativa, [confirmar cada abertura de documento original](../adr/ADR-271.md) após aviso de exposição integral. Revalidar o acesso no servidor e manter as demais telas protegidas. A visualização não concede permissão de exportação.
- Permitir [expandir grupos de forma independente](../adr/ADR-247.md), inclusive pelo teclado. Manter atalhos e rodapé visíveis durante a rolagem central e indicar o grupo da tela ativa mesmo quando recolhido.
- [Guardar no dispositivo o estado da barra e de cada grupo](../adr/ADR-248.md) por usuário e workspace. Restaurar após autenticação e validação do espaço, respeitando as permissões atuais e sem armazenar dados financeiros.
- [Alterações não salvas](../adr/ADR-250.md). Identificar origem e destino e permitir salvar na origem e trocar, descartar e trocar ou continuar editando. Se o usuário optar por salvar, aguardar o sucesso confirmado pelo servidor. Em erro ou dúvida, suspender a troca e preservar apenas o preenchimento autorizado.
- [Verificar o salvamento ao reconectar](../adr/ADR-251.md). Consultar automaticamente a operação original e oferecer “Verificar novamente” se persistir a dúvida. Manter a troca suspensa até confirmar o sucesso e revalidar o pedido e o destino. Não reenviar automaticamente a gravação.
- [Verificar pendências ao reabrir o desktop](../adr/ADR-252.md) no mesmo dispositivo. Proteger a referência temporária por usuário e workspace, sem dados financeiros ou credenciais. Exigir autenticação e autorização atuais, sem reenviar a gravação nem retomar a troca anterior. Remover a referência após conclusão ou expiração.
- [Ao sair da conta](../adr/ADR-253.md), avisar sobre salvamentos sem confirmação e apagar apenas as referências dessa conta no dispositivo, mesmo sem conexão. Orientar a conferência na origem antes de repetir o lançamento.
- [Quando a sessão expirar por tempo](../adr/ADR-254.md), interromper as consultas e ocultar as pendências. Preservar as referências protegidas até o prazo original. Exigir nova autenticação da mesma conta e autorização atual para consultar.
- [Após encerramento remoto](../adr/ADR-255.md), apagar apenas as referências da sessão encerrada assim que o desktop receber a confirmação do servidor ou quando vencerem, o que ocorrer primeiro. Preservar as demais sessões.
- [Após revogação confirmada](../adr/ADR-256.md), ocultar os dados, interromper as consultas e remover somente as referências afetadas do usuário. Preservar as operações ainda autorizadas.
- [Se perder acesso ao workspace ativo](../adr/ADR-257.md), exibir tela neutra e exigir escolha explícita de um espaço autorizado, mesmo se restar apenas um. Revalidar o destino. Oferecer suporte se a lista estiver vazia e distinguir falhas de rede.
- [Se perder acesso apenas ao recurso aberto](../adr/ADR-258.md), manter o workspace e voltar à lista autorizada sem selecionar outro recurso. Atualizar filtros e totais. Se a seção ficar indisponível, abrir a visão inicial permitida.
- [Atualizar a tela de consulta ativa ao reconectar](../adr/ADR-259.md). Revalidar sessão, workspace e permissões, preservar filtros autorizados e descartar respostas antigas. Limitar as tentativas e oferecer “Tentar novamente” se a falha persistir. Excluir formulários em edição e salvamentos pendentes.
- [Se a conexão cair antes do envio](../adr/ADR-260.md), ocultar e bloquear o formulário, preservando os campos apenas na memória da sessão. Revalidar a mesma sessão, o espaço de origem, as permissões e os campos antes da revisão. Exigir “Salvar”. Descartar ao fechar o aplicativo, encerrar ou expirar a sessão ou perder a autorização.
- [Se a versão mudou durante a queda](../adr/ADR-261.md), comparar as divergências autorizadas. Permitir aceitar a versão atual sem gravar ou reaplicar alterações escolhidas e salvar explicitamente. Renovar a comparação se a versão mudar outra vez.
- [Em conflito no mesmo campo](../adr/ADR-262.md), mostrar o valor original como referência e permitir escolher entre o valor atual e a edição local. Manter o original apenas na memória da sessão.
- [Exigir escolha explícita por campo conflitante](../adr/ADR-263.md), sem pré-seleção. Mostrar o progresso e bloquear o salvamento enquanto houver conflitos pendentes. Permitir manter toda a versão atual sem gravar.
- [Ao renovar a comparação](../adr/ADR-264.md), destacar escolhas ainda válidas, reabrir conflitos novos ou afetados sem seleção, atualizar o progresso e exigir nova ação para salvar.
- [Ao trocar de workspace](../adr/ADR-249.md), abrir a mesma seção se autorizada ou a visão inicial permitida. Limpar dados, filtros e seleções anteriores, ignorar respostas atrasadas e atualizar o cabeçalho e o menu conforme as permissões do destino.
- Espaço pessoal criado no onboarding. A [configuração inicial adaptativa](../adr/ADR-088.md) reutiliza esse espaço e permite retomar o progresso privado em outro dispositivo autenticado, inclusive por formulário manual. O servidor escolhe a próxima etapa e restringe a [explicação externa](../adr/ADR-228.md) a categorias predefinidas de objetivo e progresso, sem enviar o rascunho privado.
- Resumo editável antes da confirmação. Reenvios não duplicam cadastros ou saldos iniciais. Convites exigem ação explícita.
- Espaços individuais e compartilhados.
- Convite de membros. O [retorno por novo convite após a saída](../adr/ADR-182.md) cria outro vínculo. Preservar o histórico e exigir nova inclusão em cada recurso restrito de terceiros, mesmo que o papel seja o mesmo.
- [Transferência voluntária de projeto](../adr/ADR-184.md) entre participantes elegíveis do mesmo espaço. Revalidar as duas partes no aceite e invalidar a solicitação se o titular sair antes da confirmação.
- Se o titular sair sem concluir a transferência, [preservar a consulta ao projeto](../adr/ADR-185.md) somente para participantes anteriores ainda autorizados pelo mesmo vínculo. Não atribuir titularidade automática ao administrador.
- [Regularização da titularidade de projeto](../adr/ADR-186.md) com solicitação e aprovação por pessoas distintas. Revalidar vínculos, acesso ao projeto, permissões de cada parte e pendência da titularidade. Registrar a decisão na auditoria.
- [Sucessão previamente indicada por projeto](../adr/ADR-187.md) na ausência de outro aprovador habilitado. Exigir aceite após a saída e revalidar a indicação, o vínculo original e a elegibilidade. Auditar a operação.
- [Suspensão temporária](../adr/ADR-183.md) com bloqueio de acesso ao espaço. Permitir ao titular revisar e retirar seleções durante a suspensão. Ao reativar o mesmo vínculo, conferir o papel atual e as seleções vigentes por recurso restrito de terceiros.
- [Visibilidade privada, compartilhada ou restrita](../adr/ADR-174.md) por conta, projeto, documento e carteira de criptoativos. A seleção de membros respeita o vínculo ativo e a permissão de consulta pelo papel.
- [Privacidade por padrão](../adr/ADR-175.md) para novos recursos desses quatro tipos com titular identificado. Mostrar o público antes da confirmação.
- [Delegação explícita por recurso restrito](../adr/ADR-176.md) para gerir participantes, com histórico e revisão dos acessos pelo titular após revogação. Somente o titular altera a modalidade de visibilidade e concede ou revoga delegações.
- [Encerramento das delegações afetadas por perda da permissão de gestão](../adr/ADR-177.md), com registro do motivo e aviso ao titular. Mesmo após recuperar o papel, o membro precisa de nova concessão para gerir participantes. Preservar a consulta ainda autorizada.
- [Titular explícito para novos recursos de rotinas automáticas](../adr/ADR-178.md). Sugerir o criador, exigir confirmação e obter a aceitação de outra pessoa indicada antes de criar recursos para ela.
- [Renovar a aceitação do titular](../adr/ADR-179.md) antes de aplicar mudanças de origem, tipo de recurso criado ou público autorizado. Ajustar apenas o horário preserva a aceitação.
- Enquanto o titular avalia a proposta, [manter a versão aceita](../adr/ADR-180.md) somente se ainda autorizada e isolada da alteração pendente. Respeitar revogações e pausas explícitas.
- [Substituir propostas pendentes em uma única operação](../adr/ADR-181.md). Vincular o aceite à versão examinada, preservar o histórico e mostrar as diferenças autorizadas se a proposta tiver sido substituída.
- [Edição do planejamento por projeto](../adr/ADR-188.md) com concessão individual revogável pelo titular. Revalidar vínculo, papel, consulta e concessão antes de salvar.
- [Confirmação individual dos editores pelo novo titular](../adr/ADR-189.md) ao assumir o projeto ou posteriormente. Preservar a consulta autorizada e bloquear o salvamento sem confirmação, inclusive em formulários já abertos.
- Papéis e permissões, inclusive para consultar, publicar, alterar e desativar [regras compartilhadas de classificação](../adr/ADR-096.md).
- Isolamento.
- [Exportação integral ou seletiva](../adr/ADR-202.md) de um workspace por solicitação, com filtros por categoria, recurso e período aplicável. Mostrar resumo antes da confirmação e validar permissões no servidor. Documentos e anexos exigem seleção explícita nos dois modos.
- [Confirmar a exportação com privacidade ativa](../adr/ADR-272.md). Proteger o resumo, permitir revelar detalhes individualmente e avisar que o arquivo contém os dados reais autorizados, sem desativar a privacidade global.
- [Exportar em CSV, JSON ou ambos](../adr/ADR-206.md) na mesma solicitação. Preservar a seleção autorizada, os valores decimais, as moedas, as taxas históricas e a distinção entre previsto e realizado.
- [Pacote ZIP](../adr/ADR-207.md) com pastas para os formatos escolhidos e os anexos autorizados, índice em texto e inventário em JSON com versão, caminhos e contagens por conjunto.
- [Permissões de exportação separadas no papel](../adr/ADR-204.md) para recursos próprios e de terceiros. Para os próprios, exigir vínculo ativo, consulta vigente, titularidade atual e permissão correspondente, sem concessão a si mesmo.
- [Exportação de recursos de terceiros](../adr/ADR-203.md) condicionada a vínculo ativo, papel compatível, consulta vigente e concessão explícita do titular por membro e recurso. Permitir revogar a exportação separadamente.
- [Revisão após revogação de acesso](../adr/ADR-205.md). Bloquear o pacote anterior, preservar os filtros e solicitar confirmação dos itens ainda autorizados antes de gerar novo arquivo. Encerrar sem download se o vínculo terminou ou a seleção ficou vazia.
- [Central de exportações](../adr/ADR-208.md) com situação atual e aviso privado após a geração em segundo plano. Enviar aviso ao e-mail verificado sem anexo, link direto, identificação do espaço, nomes de arquivos ou valores. Liberar o download no aplicativo somente ao solicitante com sessão válida e permissões revalidadas.
- Com a privacidade ativa, [lembrar que o ZIP contém dados sem ocultação](../adr/ADR-273.md) junto ao botão de download, inclusive para leitores de tela. Manter a privacidade ativa sem nova confirmação.
- [ZIP temporário disponível por até 24 horas](../adr/ADR-209.md) a partir da disponibilização. Exibir o vencimento, permitir exclusão antecipada e bloquear novos downloads ao expirar ou excluir. Remover automaticamente o ZIP sem alterar os originais.
- [Tolerância de até 15 minutos após o vencimento](../adr/ADR-210.md) apenas para a transferência já ativa na mesma conexão. Bloquear reinícios e reconexões. Interromper imediatamente por exclusão do ZIP, encerramento da sessão ou revogação de acesso.
- [Desativação e exclusão independentes de workspaces](../adr/ADR-211.md), com confirmação própria. Desativar suspende o uso e as automações, preservando dados e documentos sem agendar exclusão. Excluir é definitivo e encerra as automações. Preservar os demais espaços.
- [Permissões separadas para desativar e reativar](../adr/ADR-212.md) um workspace compartilhado. O proprietário pode conceder e revogar cada uma por membro elegível. Revalidar no servidor a cada confirmação e auditar alterações e ações. A delegação não autoriza exclusão nem acesso adicional a dados privados.
- [Retomada de automações após revisão](../adr/ADR-213.md). Avisar os responsáveis e exigir confirmação individual ou em lote por quem puder gerenciar cada rotina. Retomar no próximo horário previsto, sem disparos retroativos automáticos.
- [Somente o proprietário atual pode excluir o workspace compartilhado](../adr/ADR-214.md). Verificar a titularidade no servidor ao solicitar e confirmar, inclusive com o espaço inativo. Mostrar o impacto antes da confirmação e auditar a ação.
- [Verificar a exclusão por domínio e etapa](../adr/ADR-215.md), mantendo o acesso bloqueado. Repetir apenas as pendências elegíveis. Informar retenções previstas em política separadamente das falhas, sem declarar remoção integral enquanto houver dados retidos.
- [Retenção por categoria e finalidade após exclusão](../adr/ADR-216.md). Remover dados sem finalidade de retenção aprovada. Documentar justificativa, escopo mínimo, acesso, término e procedimento de eliminação de cada retenção. Verificar a remoção ao término.
- [Verificar automaticamente exclusões ao restaurar backups](../adr/ADR-217.md). Reaplicar exclusões e restrições antes de liberar o ambiente. Manter o isolamento se houver divergências ou faltar o registro atualizado. Auditar a recuperação.
- [Manter a entrada mínima de exclusão](../adr/ADR-218.md) enquanto uma cópia recuperável ou restauração em curso puder reintroduzir os dados. Se faltar evidência, preservar a entrada para revisão. Tratar a auditoria separadamente.
- [Exclusão guiada da conta](../adr/ADR-219.md). Listar os espaços compartilhados do proprietário, inclusive inativos. Permitir transferir cada espaço mediante aceite, confirmar separadamente sua exclusão ou cancelar o pedido da conta. Revalidar as titularidades no servidor antes de concluir. Bloquear a conclusão enquanto houver pendências e preservar a privacidade dos recursos.
- [Ao cancelar a exclusão da conta](../adr/ADR-220.md), mostrar previamente e invalidar apenas os convites de transferência ainda pendentes daquele pedido. Preservar convites independentes e decisões já efetivadas. Em caso de concorrência, prevalece a primeira operação efetivada no servidor.
- [Confirmação final da exclusão da conta](../adr/ADR-221.md). Avisar o solicitante após resolver as pendências. Mostrar as transferências concluídas, espaços excluídos e dados a eliminar ou reter. Permitir confirmar ou cancelar. Revalidar o pedido e as titularidades no servidor e voltar ao fluxo guiado se surgir nova pendência.
- [Vencimento do pedido de exclusão da conta](../adr/ADR-222.md). Contar [sete dias corridos (168 horas)](../adr/ADR-223.md) desde a disponibilização da confirmação final. Exibir o vencimento no aviso e na tela e validá-lo no servidor. Ao vencer, encerrar apenas o pedido, manter a conta ativa e preservar ações concluídas. Exigir nova solicitação para excluir a conta.

**Papéis inicialmente considerados**

- Superadministrador (administrador geral da plataforma). A [revisão de trechos de feedback](../adr/ADR-224.md) exige autorização e atribuição vigente ao caso.
- Administrador.
- Suporte. Esse papel não concede acesso ao feedback das respostas nem ao conteúdo privado do workspace.
- Proprietário de workspace.
- Membro.
- Visualizador.

Um administrador da plataforma não terá automaticamente acesso
aos documentos e dados financeiros privados dos usuários.

## Melhoria futura fora da V1.0

MFA opcional no acesso cotidiano e obrigatório nas ações sensíveis, com aproveitamento limitado da verificação recente. Ver [adiamento e desenho aprovado](../adr/ADR-192.md).

[Catálogo](INDEX.md)
