# FEATURE 31 — ADMINISTRAÇÃO DA PLATAFORMA

**V1.0 · escopo preliminar** · v1.83 · 28/12/2026 · [Índice](../INDEX.md)

- Validar as permissões específicas de cada ação administrativa.
- Dashboard administrativo.
- [Internacionalização](../adr/ADR-281.md) com interface somente em português brasileiro na V1.0. Compartilhar catálogo de textos, erros, rótulos acessíveis e formatação de datas, números, moedas e criptoativos entre desktop e portal.
- [Escolher o formato regional](../adr/ADR-282.md) entre Brasil (padrão) e Estados Unidos, com exemplos antes da alteração. Preservar idioma, moedas, precisão, fuso financeiro e formatos de exportação.
- [Esclarecer números ambíguos](../adr/ADR-283.md) digitados ou colados. Exibir as duas leituras válidas distintas com a unidade, sem pré-seleção, e bloquear o salvamento até a escolha. Preservar a validação decimal no servidor.
- [Esclarecer datas ambíguas](../adr/ADR-284.md) digitadas ou coladas. Mostrar as duas datas válidas distintas com o mês por extenso, sem pré-seleção, e bloquear o salvamento até a escolha. Dispensar nova escolha para datas inequívocas ou selecionadas no calendário. Validar a data civil no servidor.
- [Aparência do portal](../adr/ADR-238.md) com Sistema como padrão e seleção manual de Claro ou Escuro independente do desktop. [Recuperar a preferência do portal](../adr/ADR-239.md) após autenticação em cada dispositivo. Em Sistema, seguir a aparência local.
- [Fila restrita de revisão de falhas](../adr/ADR-168.md) para tarefas com tentativas esgotadas. Acompanhar execução, rotina, categoria do erro, tentativas, última falha, responsável, situação e justificativa da resolução. Preservar o histórico original e exigir autorização específica para reprocessar.
- [Reprocessamento seletivo](../adr/ADR-169.md) com prévia das unidades reutilizáveis, pendências e dependências. Vincular a nova execução à revisão e à falha original. Exigir nova autorização antes de ampliar o escopo.
- [Reprocessamento em lote](../adr/ADR-170.md) restrito à seleção autorizada de tarefas da mesma rotina, causa confirmada e escopo de permissão. Revalidar cada item, registrar seu resultado e submeter novas falhas a outra revisão.
- [Análise do feedback exclusiva do administrador geral](../adr/ADR-234.md), incluindo painel, indicadores, fila, avaliações e avisos sinalizados. Aplicar no servidor. Usar os resultados para orientar ajustes testados e versionados nas respostas. Preservar as restrições adicionais de acesso aos trechos.
- Na [Central de Ajuda e Sugestões](../adr/ADR-235.md), separar as filas e permissões. O administrador geral [avalia sugestões e atualiza sua situação](../adr/ADR-310.md). Pode enviar ao autor uma mensagem sobre a decisão. Manter as notas internas de sugestões separadas e acessíveis apenas ao administrador geral. O suporte autorizado responde no aplicativo com acesso limitado ao chamado. Em [solicitações sobre versões retiradas](../adr/ADR-307.md), exibir somente os dados enviados pelo usuário, sem recompor campos removidos. Revalidar a permissão em cada consulta ou resposta. Não conceder acesso ao feedback ou ao workspace pelo atendimento.
- Usar na fila e nos detalhes as [seis situações dos chamados](../adr/ADR-326.md) exibidas ao autor. Indicar quem deve responder, preservar o histórico por protocolo e distinguir solução apresentada de atendimento encerrado.
- Distinguir no histórico o [encerramento por confirmação ou por prazo com aviso](../adr/ADR-327.md). Se o autor ainda precisar de ajuda, cancelar o encerramento previsto e devolver o chamado à fila em “Aguardando suporte”.
- [Contar sete dias corridos](../adr/ADR-328.md) a cada nova resolução e programar o lembrete 48 horas antes do encerramento. Exibir o prazo atualizado e impedir encerramento automático sem aviso ou antes de transcorridas 48 horas do envio efetivo.
- Devolver o [chamado reaberto](../adr/ADR-329.md) à fila em “Aguardando suporte”. Registrar data e motivo da reabertura e preservar o protocolo, as mensagens e os encerramentos anteriores.
- [Navegar entre chamados vinculados](../adr/ADR-330.md) nos dois sentidos somente quando o atendente tiver acesso a ambos. Revalidar cada abertura e omitir referências sem autorização. Manter históricos separados.
- [Filtrar a fila por categoria](../adr/ADR-331.md), localizar chamados sem classificação e permitir à equipe autorizada atribuir ou corrigir a categoria. Preservar histórico e permissões. Restringir os resultados e totais à fila autorizada.
- [Destacar o impacto informado pelo autor](../adr/ADR-332.md) com rótulo legível na fila. Permitir à equipe autorizada revisar o impacto e definir a prioridade, preservando o relato original. A resposta do autor por si só não reordena a fila.
- [Classificar os chamados por prioridade](../adr/ADR-333.md) em Baixa, Normal, Alta ou Crítica. Avaliar impacto, alcance, alternativas, gravidade e urgência. Manter a situação do atendimento independente da prioridade e sem promessa de prazo.
- [Escalonar automaticamente chamados críticos](../adr/ADR-334.md) após confirmação da equipe. Destacar o protocolo na fila, avisar os responsáveis autorizados no portal sem duplicar alertas e registrar data, hora e quem assumiu o atendimento. Revalidar o acesso no envio, na abertura e na atribuição.
- [Exibir o tempo desde a abertura e a prioridade](../adr/ADR-335.md) dos chamados que aguardam a primeira resposta. A equipe avalia quando intervir, sem metas ou alertas de vencimento para essa etapa.
- [Assumir chamados disponíveis e devolver os próprios à fila](../adr/ADR-336.md). Validar a autorização e a disponibilidade no servidor, mantendo um responsável por vez. O administrador geral não atribui nem transfere chamados a terceiros.
- [Devolver os próprios chamados individualmente ou em lote](../adr/ADR-338.md) após seleção, revisão e confirmação. Validar cada atribuição no servidor e informar sucessos e falhas. Preservar histórico, situação, prioridade e atribuições posteriores, sem escolher substitutos.
- [Registrar notas internas por chamado](../adr/ADR-339.md) com autor, data e hora em área separada das respostas ao usuário. Revalidar a permissão de atendimento em cada consulta e registro. Preservar as notas na troca de responsável e excluí-las das consultas e notificações do usuário.
- [Vincular correções às notas internas](../adr/ADR-340.md) do mesmo chamado. Permitir a correção por outro atendente autorizado. Sinalizar a nota corrigida, preservar o original e destacar a correção com autor, data e hora.
- [Permitir a sinalização de conteúdo sensível](../adr/ADR-343.md) por qualquer atendente com acesso à nota ou correção. Validar o acesso no servidor e registrar o sinalizador e o motivo predefinido sem copiar o texto nem conceder permissão de revisão.
- [Ocultar imediatamente a nota ou correção sinalizada](../adr/ADR-341.md). Exigir permissão específica sobre o chamado para revisar o original e as correções. Remover os trechos sensíveis ou todo o texto e auditar responsável, data, hora e motivo sem reproduzir o conteúdo.
- [Permitir ao administrador geral delegar a revisão por chamado](../adr/ADR-342.md) a revisores com acesso ao protocolo. Auditar concessões e revogações. Revalidar as permissões em cada leitura e remoção. A delegação não inclui feedback da IA.
- [Permitir que o próprio revisor libere um registro sinalizado por engano](../adr/ADR-344.md) mediante justificativa obrigatória. Preservar o histórico e registrar responsável, data, hora e justificativa sem copiar o conteúdo. Respeitar as permissões vigentes e manter as demais ocorrências pendentes ocultas.
- [Devolver automaticamente à fila autorizada](../adr/ADR-337.md) os chamados em andamento afetados pela revogação confirmada da permissão do responsável. Bloquear o acesso imediatamente e preservar protocolo, histórico, situação e prioridade. Não atribuir substituto nem devolver chamados por desconexão ou saída normal.
- Somente o administrador geral pode [agrupar sugestões por tema](../adr/ADR-311.md), consultar os originais e os totais por grupo e vincular ou desvincular solicitações manualmente. Preservar a situação e o histórico de cada sugestão.
- O administrador geral pode [pedir à IA recomendações de temas](../adr/ADR-312.md), revisar as justificativas e confirmar cada vínculo, escolher outro tema ou ignorar a proposta. Filtrar os dados e validar permissões, orçamento e propostas no servidor. Manter a triagem manual disponível.
- Reservar ao administrador geral a [atualização em lote da situação](../adr/ADR-313.md) com seleção explícita e revisão antes da confirmação. Manter a edição individual. Validar cada item no servidor, preservar alterações concorrentes e informar resultados por protocolo, sem enviar mensagens automaticamente.
- Permitir exclusivamente ao administrador geral [enviar mensagens em lote](../adr/ADR-314.md) com seleção explícita de protocolos, prévia e confirmação independente da situação. Registrar entregas privadas, apresentar resultados por protocolo e reprocessar pendências sem duplicar mensagens.
- [Indicadores agregados de feedback](../adr/ADR-090.md) por tarefa, provedor, modelo, prompt, política e período. Acompanhar participação, satisfação e motivos, sem expor conversas privadas.
- Acompanhar [avisos documentais sinalizados](../adr/ADR-233.md) em indicador agregado próprio. Separar relatos de erros confirmados e da satisfação com o resumo. Preservar a privacidade e exigir revisão antes de alterar proteções.
- [Revisão de feedback restrita ao administrador geral responsável pelo caso](../adr/ADR-224.md). Mostrar apenas dados mínimos na fila. A cada leitura, validar o compartilhamento explícito, papel, autorização e atribuição. Encerrar o acesso anterior na troca de responsável e auditar cada consulta sem copiar o trecho. Bloquear imediatamente novas leituras após [revogação ou retirada do voto](../adr/ADR-225.md), inclusive em casos abertos.
- [Eliminar a cópia de feedback após revogação](../adr/ADR-226.md). Repetir tentativas elegíveis, auditar o resultado sem copiar o trecho e manter o bloqueio inclusive em falhas e restaurações.
- [Bloquear a leitura e iniciar a eliminação](../adr/ADR-227.md) ao encerrar o caso ou completar 30 dias corridos desde o compartilhamento, o que ocorrer primeiro. Troca de responsável e reabertura não renovam a autorização. Preservar indicadores agregados e auditoria sem conteúdo privado.
- [Interface MCP administrativa](../adr/ADR-086.md) com acesso restrito por rotina, identidades próprias para agentes e auditoria. Sem acesso implícito a dados privados.
- Usuários.
- Papéis e permissões.
- Configurações globais.
- [Retomada após pausa administrativa](../adr/ADR-167.md) com período suspenso, ocorrências afetadas e próximo horário. Retomar apenas os próximos agendamentos por padrão. Registrar a escolha explícita do administrador autorizado para recuperar também as ocorrências históricas elegíveis.
- Moedas, fontes cambiais e fontes de preços de criptoativos. [Configuração e supervisão das coletas diárias](../adr/ADR-087.md), com alertas e novas tentativas autorizadas.
- Provedores e modelos de IA.
- Catálogo de modelos.
- [Ativação explícita por tarefa e ambiente](../adr/ADR-060.md), independente da aprovação técnica. Revisão das evidências, suspensão, retorno a versões elegíveis e histórico auditável das mudanças.
- Configuração versionada de [mínimos por tarefa](../adr/ADR-059.md) e acompanhamento dos estados de avaliação, sem flexibilizar controles críticos.
- [Avaliação por tarefa](../adr/ADR-058.md) com casos versionados, bloqueios por falhas críticas e orçamento próprio para benchmarks. Incluir [pares de cenários por perfil documental](../adr/ADR-139.md) no mesmo conjunto de avaliação. Exibir [resultados individuais e taxa de acerto por par](../adr/ADR-140.md) por perfil e configuração, com totais previstos, conclusivos, aprovados e inconclusivos. Sem pares conclusivos, indicar taxa indisponível. Acrescentar a [comparação nos pares conclusivos comuns](../adr/ADR-141.md), com cobertura individual e totais de pares comuns e excluídos. Sem pares comuns, preservar os resultados individuais e indicar comparação indisponível.
- Versionamento de prompts.
- Configuração versionada do [roteamento de LLMs por tarefa](../adr/ADR-057.md), com prioridades, alternativas autorizadas e limites.
- Consumo e custo de IA, distinguindo [reservas por tentativa](../adr/ADR-061.md), consumo contabilizado e orçamento disponível.
- [Conciliação de consumo de IA](../adr/ADR-062.md) com quantidade e valor das pendências, tempo de espera, provedor, modelo, histórico, evidências, notificações e resolução manual autorizada e auditável.
- Quotas.
- [Perfis versionados de execução por tarefa](../adr/ADR-063.md) com limites de tokens, contexto, etapas, chamadas, repetições, duração e custo. Definir [prioridade e desempate das memórias opcionais](../adr/ADR-101.md) sem expor o conteúdo pessoal.
- Feature flags.
- Perfis de processamento documental.
- Configurações de OCR, chunking, embeddings e RAG.
- [Monitoramento das filas por estado e motivo da espera](../adr/ADR-171.md), com total pendente, quantidade elegível e espera elegível máxima por fila.
- [Alertas de espera prolongada](../adr/ADR-172.md) por fila e classe, com janela configurável, alerta crítico imediato, agrupamento de avisos e comunicação de normalização.
- [Sinalização de falhas de coleta](../adr/ADR-173.md) após tolerância configurável, com horário da última leitura válida e preservação dos alertas de espera até nova avaliação.
- [Gestão de guardrails](../adr/ADR-089.md) com histórico de versões, testes antes da ativação, estatísticas de bloqueios por motivo, revisão de falsos positivos, alertas de incidentes e auditoria. Registrar separadamente segurança e qualidade nos [pares de resumos com e sem instruções indevidas](../adr/ADR-142.md).
- Logs.
- Auditoria.
- Desempenho.
- Integrações.
- Comunicação com usuários.
- Gestão futura de planos e assinaturas.

[Perfis documentais especializados](../ai/PROFILES.md)

O [perfil genérico provisório](../adr/ADR-114.md) exige versionamento e rastreabilidade na transição para o perfil especializado. Permitir configurar e versionar por tipo os [critérios de confiança, identificação, legibilidade e conflito](../adr/ADR-115.md). Após a [divisão confirmada de um PDF](../adr/ADR-116.md), rastrear o perfil efetivo por parte e tipo validado.

[Verificar o histórico de versões](../adr/ADR-143.md) antes e depois de uma mudança compatível de estratégia e de sua reversão. Rastrear versões e dependências de cada etapa no [reprocessamento seletivo após correção de tipo](../adr/ADR-117.md).

Revisar e aprovar o [plano de atualização por impacto](../adr/ADR-118.md) separadamente da ativação do perfil. Acompanhar progresso, custos, desempenho, falhas e novas tentativas, com pausa e retomada de lotes sem expor conteúdo privado. Definir os critérios de avanço do [lote piloto](../adr/ADR-119.md) no plano de grande impacto. Exibir resultados agregados e o motivo da pausa quando faltarem evidências ou algum critério obrigatório falhar.

O [piloto isolado](../adr/ADR-120.md) permite comparar gerações em testes autorizados. Resultados inconclusivos ou reprovados ficam impedidos de publicação. Permitir a [restauração administrativa da geração anterior](../adr/ADR-121.md) enquanto disponível e válida, com revalidação de versões e permissões e reprocessamento seletivo quando necessário.

Configurar e versionar por perfil os critérios de qualidade e cobertura para o [OCR seletivo por página](../adr/ADR-122.md). Os perfis devem permitir rastrear a origem, a confiança e as dependências de cada campo para a [revisão de leituras incertas](../adr/ADR-123.md), preservando a privacidade documental.

Manter a rastreabilidade das versões usadas para [preservar correções humanas compatíveis](../adr/ADR-124.md) sem expor conteúdo privado.

Os perfis orientam a [reconstrução de tabelas entre páginas](../adr/ADR-125.md) conforme a estrutura e o contexto de cada tipo documental. Configurar e versionar por perfil o [tamanho dos blocos de linhas](../adr/ADR-126.md), preservando os limites de documento, tabela, conta e moeda.

Preservar a rastreabilidade dos [vínculos entre cláusulas](../adr/ADR-127.md) ao alterar perfis e reprocessar contratos. A configuração de perfis para [vínculos entre contratos e aditivos](../adr/ADR-128.md) preserva a confirmação humana e o controle de acesso aos dois arquivos. Os perfis contratuais devem distinguir assinatura e data de efeito para o [histórico por cláusula e assunto](../adr/ADR-129.md).

## Melhoria futura fora da V1.0

MFA para acesso humano à administração e ampliação de privilégios. Ver [adiamento e desenho aprovado](../adr/ADR-192.md).

[Catálogo](INDEX.md)
