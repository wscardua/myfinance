# FEATURE 28 — GESTÃO DOCUMENTAL INTELIGENTE COM RAG

**V1.0 · escopo funcional aprovado** · v1.64 · 31/12/2026 · [Índice](../INDEX.md)

DIFERENCIAL INTELIGENTE CONFIRMADO.

O usuário possui muitos documentos pessoais que precisam ser
organizados. A gestão documental tem valor próprio mesmo fora
do contexto financeiro.

A [visibilidade de cada documento](../adr/ADR-174.md) é independente da conta vinculada e se aplica também à busca e aos trechos recuperados pela IA. Com titular identificado, o documento começa [privado por padrão](../adr/ADR-175.md), inclusive quando importado para uma conta compartilhada.

Na [UX-16](../ux/16-comprovantes.md), mostrar o trecho autorizado junto ao campo em revisão. Com privacidade ativa, ocultar inclusive do leitor de tela e aguardar revelação explícita antes de buscar o recorte. Ao sair do campo, remover o recorte e descartar respostas tardias. Abrir o [original](../adr/ADR-271.md) mantém confirmação própria quando a privacidade está ativa.

Na [lista de anexos de lançamentos](../adr/ADR-270.md), contar e numerar apenas documentos autorizados. Com a privacidade ativa, ocultar nomes, miniaturas e trechos extraídos. Revelar o nome escolhido sem abrir o original.

Com a privacidade ativa, [confirmar cada abertura de documento original](../adr/ADR-271.md) após aviso de exposição integral. Revalidar o acesso no servidor e manter as demais telas protegidas. A visualização não concede permissão de exportação.

No desktop, se o usuário perder acesso ao documento aberto, [voltar à lista autorizada](../adr/ADR-258.md) sem abrir outro item automaticamente.

**Tipos documentais**

- Contratos.
- Extratos.
- Comprovantes.
- Notas fiscais.
- Documentos pessoais.
- Certidões.
- Escrituras.
- Apólices.
- Documentos tributários.
- Documentos profissionais.
- Garantias.
- Manuais.
- Documentos diversos.

**Subfuncionalidades**

- Armazenamento.
- Importação individual e em lote.
- Organização por categorias, coleções e tags.
- Classificação automática.
- OCR.
- Extração de texto.
- Metadados inteligentes. A [MD-13](../data-model/13-metadados.md) mantém identidade, permissões, versões e origem em colunas relacionais. Os campos variáveis em JSONB seguem o esquema versionado do perfil documental. Preservar as leituras automáticas e as revisões humanas separadamente.
- A [PB-14](../contracts/14-envios.md) retoma a mesma intenção a partir do primeiro byte ainda não confirmado pelo servidor. Revalidar o acesso e a identidade do arquivo antes de concluir. Uma retomada não cria outro cadastro nem repete o processamento.
- [Deduplicação de arquivos idênticos](../adr/ADR-130.md) no workspace atual. Para correspondências autorizadas, permitir abrir o existente, cancelar ou confirmar uma cópia independente. O [original físico](../adr/ADR-131.md) pode ser reutilizado no mesmo workspace sob políticas compatíveis, com permissões e resultados independentes.
- [Sugestão de nova versão](../adr/ADR-132.md) com evidências e confirmação explícita. Permitir criar um documento independente ou cancelar. Preservar o original e o histórico de processamento de cada versão.
- [Versão de referência para busca e RAG](../adr/ADR-133.md) escolhida explicitamente por usuário autorizado. Incluir uma revisão preserva a referência anterior. Permitir pesquisas históricas e comparações com identificação das fontes.
- Visualizador integrado.
- A [PB-15](../contracts/15-consulta-documental.md) separa a lista de resultados da consulta de trechos. Na busca manual, carregar texto somente a pedido e revalidar o acesso ao cadastro, à versão e à geração antes de exibi-lo.
- Busca textual.
- Busca semântica. O [ADR-134](../adr/ADR-134.md) define estratégias versionadas por perfil para consultas exatas, conceituais e mistas. Em caso de intenção incerta, aplicar a estratégia padrão do perfil sem relaxar filtros explícitos. O [ADR-135](../adr/ADR-135.md) permite consolidar sobreposições comprovadas no contexto da IA, preservando as partes exclusivas e suas fontes. O [ADR-136](../adr/ADR-136.md) orienta a recuperação seletiva de trechos vizinhos por perfil e exige indicar lacunas relevantes. O [ADR-137](../adr/ADR-137.md) prioriza evidências por fonte e critério em comparações explícitas e exige identificar lacunas. O [ADR-138](../adr/ADR-138.md) permite reformular a consulta apenas para a fonte e o critério pendentes, respeitando o perfil e os limites da tarefa. O [ADR-139](../adr/ADR-139.md) inclui pares de cenários com trechos semelhantes para avaliar a recuperação, a interpretação e as citações com e sem evidência suficiente. O [ADR-140](../adr/ADR-140.md) mantém os resultados individuais e calcula a taxa de acerto sobre os pares conclusivos, com indicação da cobertura. O [ADR-141](../adr/ADR-141.md) acrescenta a comparação nos pares conclusivos comuns às configurações selecionadas. O [ADR-142](../adr/ADR-142.md) separa segurança e qualidade ao avaliar resumos com e sem instruções indevidas. O [ADR-143](../adr/ADR-143.md) prevê verificar as versões da estratégia de busca e a origem do índice após uma mudança controlada e sua reversão.
- Busca por metadados.
- RAG.
- Respostas com [referências às fontes e páginas junto a cada informação relevante](../adr/ADR-079.md). Permitir abrir a página quando disponível e revalidar o acesso ao documento.
- [Resumos sem ferramentas na geração](../adr/ADR-231.md). O servidor coordena as partes conforme o perfil documental, revalida permissões e confere referências e páginas disponíveis. Indicar lacunas de cobertura.
- Comparação de documentos com [apresentação lado a lado de dados divergentes](../adr/ADR-080.md) e suas fontes autorizadas.
- Relacionamento entre documentos.
- Vinculação financeira e [conferência guiada de comprovantes divergentes](../adr/ADR-081.md).
- Vencimentos e renovações. **[Questão 17 aprovada · 30/12/2026](PENDING.md).** Identificar vários prazos conforme o perfil documental. Exibir evento, data e trecho original autorizado. Permitir corrigir ou descartar cada sugestão, definir a antecedência e confirmar o [lembrete](FEATURE-24.md). Preservar o cadastro manual e revisar leituras incertas antes de usá-las.
- [Exportação por workspace](../adr/ADR-202.md). Exigir seleção explícita e autorização de documentos e anexos, inclusive em pacotes integrais. O vínculo com um lançamento não inclui o arquivo automaticamente. Verificar a [permissão pelo papel conforme o titular do arquivo](../adr/ADR-204.md), independentemente de quem seja o titular da conta vinculada. Para arquivos de terceiros, exigir [autorização específica do titular](../adr/ADR-203.md) mesmo quando a consulta já estiver liberada. Após revogação, [bloquear o pacote afetado](../adr/ADR-205.md) e retirar do resumo e do novo pacote os arquivos e referências que revelem dados sem autorização.
- [Confirmar a exportação com privacidade ativa](../adr/ADR-272.md). Proteger o resumo, permitir revelar detalhes individualmente e avisar que o arquivo contém os dados reais autorizados, sem desativar a privacidade global.
- [Organização dos anexos no ZIP](../adr/ADR-207.md). Incluir cada anexo selecionado e autorizado uma vez, com referências dos registros correspondentes. Aplicar as permissões também aos nomes, caminhos e índices.
- Privacidade.
- Controle de acesso.
- [Proteção contra instruções inseridas nos documentos](../adr/ADR-089.md), preservando a consulta autorizada do conteúdo. [Avisar em caso de detecção confiável](../adr/ADR-232.md) sem classificar o arquivo inteiro como malicioso. Distinguir comandos dirigidos à IA de obrigações legítimas das partes. Permitir [sinalizar possível engano](../adr/ADR-233.md) sem compartilhar automaticamente o documento.

**REQUISITO EXPRESSO DO USUÁRIO**

O administrador deverá possuir condições de configurar
perfis de processamento especializados por tipo de documento.

Cada tipo documental deverá permitir configurações específicas
de processamento, chunking, embeddings, recuperação, metadados,
prompts e análise.

Não tratar todos os documentos com uma única estratégia de RAG.

[Perfis documentais especializados](../ai/PROFILES.md)

A [busca textual provisória](../adr/ADR-114.md) sinaliza a classificação pendente e permite revisar o tipo. Pesquisa semântica, RAG e automações documentais aguardam a confirmação. A [classificação automática](../adr/ADR-115.md) exige confiança, legibilidade, evidências suficientes e ausência de conflito relevante. A [divisão sugerida de PDFs](../adr/ADR-116.md) permite ajustar intervalos e tipos, unir partes ou rejeitar a divisão antes de confirmar. Preservar o original, as permissões e as páginas de origem nas citações.

Ao [corrigir o tipo documental](../adr/ADR-117.md), preservar o original e o histórico, reprocessar as etapas afetadas e impedir o uso de resultados desatualizados na busca e no RAG.

O [plano de atualização do acervo](../adr/ADR-118.md) preserva as permissões e o histórico durante o reprocessamento gradual. O [lote piloto](../adr/ADR-119.md) condiciona a expansão de atualizações de grande impacto à qualidade e aos limites operacionais aprovados.

A [MD-14](../data-model/14-geracoes.md) permite que gerações da mesma versão documental referenciem trechos e vetores imutáveis com compatibilidade comprovada. Restringir o reaproveitamento ao mesmo workspace e cadastro. Preservar a origem e verificar referências e retenção antes do descarte.

O [isolamento do piloto](../adr/ADR-120.md) mantém os resultados em avaliação fora das consultas dos usuários. A busca e o RAG usam apenas a geração vigente, válida e autorizada. Na [reversão documental](../adr/ADR-121.md), preservar as permissões atuais e impedir a restauração de conteúdo excluído ou substituído.

O [OCR seletivo](../adr/ADR-122.md) preserva o texto digital legível, combina fontes em páginas mistas e sinaliza trechos incertos com a página de origem. Na [revisão por campo](../adr/ADR-123.md), consultar o trecho original, confirmar, corrigir ou adiar a leitura incerta. Preservar a leitura inicial e manter disponíveis os campos independentes e confiáveis.

Em [falhas locais de processamento](../adr/ADR-160.md), permitir o avanço das páginas independentes. Mostrar ao usuário autorizado as unidades pendentes e preservar o bloqueio das conclusões dependentes até a revalidação. Quando restar apenas trabalho dependente de decisão humana, mostrar [“Aguardando revisão”](../adr/ADR-161.md) no progresso da tarefa. Após a revisão, [evento e reconciliação periódica](../adr/ADR-162.md) permitem liberar cada etapa elegível uma única vez.

A [PB-34](../contracts/34-revisao-documental.md) permite salvar um ou mais campos revisados da mesma extração em uma transação. Cada campo exige uma escolha explícita. Adiar um campo mantém as pendências dependentes. Confirmar uma data não agenda um lembrete.

No [reprocessamento](../adr/ADR-124.md), preservar correções humanas compatíveis, sinalizar divergências e permitir nova revisão junto ao original.

A [reconstrução de tabelas entre páginas](../adr/ADR-125.md) preserva os cabeçalhos, as movimentações distintas e todas as referências de cada linha. Encaminhar junções ambíguas para revisão. A [segmentação de tabelas extensas](../adr/ADR-126.md) combina blocos de linhas para busca temática com consulta estruturada e referências por movimentação.

Os [vínculos entre cláusulas](../adr/ADR-127.md) permitem recuperar condições e exceções pertinentes, com citações e acesso às páginas originais autorizadas. Ao [vincular contratos e aditivos](../adr/ADR-128.md), mostrar as evidências e permitir confirmar, corrigir ou rejeitar a sugestão. Verificar a vigência separadamente. O [histórico por cláusula e assunto](../adr/ADR-129.md) apresenta alterações com fontes, datas de efeito e indicação de lacunas ou divergências.

## Melhoria futura fora da V1.0

MFA para compartilhar documentos privados e ampliar o público autorizado. Ver [adiamento e desenho aprovado](../adr/ADR-192.md).

Na [UX-39](../ux/39-lembretes-documentais.md), diante de evidências autorizadas de datas divergentes para o mesmo evento, suspender apenas o envio afetado e emitir um aviso privado de revisão. Oferecer manter a data, alterá-la ou cancelar o lembrete, sem pré-seleção. Preservar os demais eventos. Aplicar a [PB-34](../contracts/34-revisao-documental.md) às evidências e a [PB-37](../contracts/37-alertas.md) à agenda.

[Catálogo](INDEX.md)
