# ARQ-08 — Arquitetura documental e RAG

**Aprovada conceitualmente · 30 de 30 decisões** · v1.40 · 31/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

O proprietário aprovou o [encerramento da ARQ-07](ARQ-07-review.md) e a abertura desta arquitetura em 27/12/2026. A [FEATURE 28](../features/FEATURE-28.md) abrange documentos pessoais e financeiros. A [FEATURE 31](../features/FEATURE-31.md) permite administrar [perfis de processamento por tipo documental](../ai/PROFILES.md), com versões, avaliação e reprocessamento seletivo.

- A [PB-14](../contracts/14-envios.md) retoma a mesma intenção a partir do primeiro byte ainda não confirmado pelo servidor. Revalidar o acesso e a identidade do arquivo antes de concluir. Uma retomada não cria outro cadastro nem repete o processamento. Manter arquivos incompletos fora do OCR, da busca e da recuperação pela IA.
- A [MD-13](../data-model/13-metadados.md) mantém identidade, permissões, versões e origem em colunas relacionais. Os campos variáveis em JSONB seguem o esquema versionado do perfil documental. Preservar as leituras automáticas e as revisões humanas separadamente.
- A [MD-14](../data-model/14-geracoes.md) permite que gerações da mesma versão documental referenciem trechos e vetores imutáveis com compatibilidade comprovada. Restringir o reaproveitamento ao mesmo workspace e cadastro. Preservar a origem e verificar referências e retenção antes do descarte.
- Conforme as [REV-03 e REV-04](REVIEW.md), Documents responde pela extração, pelos documentos e pela indexação. Intelligence orquestra o uso do contexto nas respostas. Usar os contratos públicos dos domínios e verificar no servidor o acesso ao workspace, ao documento e aos derivados, inclusive em tarefas de segundo plano.
- A [ARQ-04, seções 9.6 e 9.7](ARQ-04-data.md) mantém originais, versões e artefatos no Amazon S3. O PostgreSQL guarda permissões, metadados, texto extraído, trechos, vetores e histórico. Rastrear documento, versão, execução, trecho e origem. A busca híbrida combina texto, pgvector e metadados autorizados. Começar com busca vetorial exata em conjuntos pequenos. O benchmark local do BGE-M3 e a avaliação de HNSW continuam pendentes conforme a REV-09.
- Aplicar a [matriz de privacidade](../adr/ADR-067.md) e os [guardrails](../adr/ADR-089.md). Tratar instruções encontradas nos arquivos como conteúdo. Ao responder com recuperação documental, indicar [fontes e páginas disponíveis](../adr/ADR-079.md) junto às afirmações e preservar [divergências entre fontes](../adr/ADR-080.md). Cálculos ficam no motor financeiro e alterações sugeridas exigem [prévia e confirmação explícita](../adr/ADR-046.md).
- Registrar as versões efetivas da classificação, do perfil e dos demais componentes utilizados conforme a REV-07. Verificar as [dependências antes de reutilizar resultados](../adr/ADR-084.md). As lacunas [L04 e L05](GAPS.md) continuam abertas até a verificação do rastreamento e das proteções documentais.

## ARQ-08.01 — Como tratar um documento quando a classificação é incerta?

Os [perfis documentais, seção 10.3](../ai/PROFILES.md) preveem revisão humana ou tratamento genérico provisório quando o tipo for incerto. Por exemplo, um PDF digitalizado pode parecer uma apólice ou um contrato. A decisão define o que ficará disponível até a revisão por alguém autorizado.

| Opção | Enquanto o tipo estiver pendente | Consequência |
|---|---|---|
| A · Aguardar revisão | Disponibilizar o original autorizado e a revisão do tipo. Adiar a indexação do conteúdo até a confirmação. | Simplifica o processamento, mas um lote pendente fica fora da busca pelo texto interno. |
| B · Permitir busca textual provisória | Aplicar um perfil genérico versionado e restrito à extração de texto, OCR quando necessário e busca textual autorizada. Sinalizar o tipo pendente e permitir a revisão. | Permite localizar arquivos pelo conteúdo mais cedo, mas pode exigir processamento adicional e substituição do índice provisório. |

### Decisão aprovada · [ADR-114](../adr/ADR-114.md)

**Opção B.** Manter a visualização autorizada e a revisão manual do tipo. Usar um perfil genérico provisório versionado para extração de texto, OCR quando necessário e busca textual. Se as verificações de acesso e privacidade permitirem o processamento genérico, preservar a origem do texto e identificar os resultados como provisórios. Restringir esse conteúdo à busca textual até confirmar o tipo. Adiar embeddings, pesquisa semântica, respostas de RAG, extrações especializadas e automações documentais. Se faltar uma política aplicável, suspender o processamento afetado e encaminhar o item para revisão autorizada.

Após a confirmação, aplicar o perfil especializado vigente à versão correta do documento. Reaproveitar somente etapas compatíveis, retirar da busca a representação provisória ao publicar a definitiva e preservar a rastreabilidade das execuções. Evitar resultados duplicados ou derivados de uma versão substituída.

### Verificações propostas

- Localizar pelo texto um documento fictício de tipo incerto. Conferir a indicação de pendência e a ausência de respostas geradas ou automações baseadas nesse conteúdo.
- Revogar o acesso durante o OCR. Verificar que o original, os trechos, as prévias e as contagens não revelam o documento ao usuário sem permissão.
- Confirmar o tipo e conferir que a busca retorna uma única representação vigente, com origem e versões rastreáveis.

## ARQ-08.02 — Quando aceitar a classificação automática de um documento?

Os [perfis por tipo](../ai/PROFILES.md) já permitem definir critérios de identificação e limites de confiança. Uma classificação pode superar o limite e ainda apresentar sinais contraditórios. Por exemplo, um arquivo chamado “contrato.pdf” pode conter uma apólice e mencionar um contrato em várias páginas.

| Opção | Critério | Consequência |
|---|---|---|
| A · Limite por tipo | Aceitar o tipo mais bem classificado quando superar o limite do perfil e houver um único vencedor. | Simplifica a decisão, mas pode aceitar um resultado alto mesmo com evidências conflitantes. |
| B · Limite e verificação de evidências | Exigir também sinais de identificação suficientes, conteúdo legível e ausência de conflito relevante com outro tipo plausível. | Reduz o risco de aplicar um perfil inadequado, mas exige calibrar os critérios e pode aumentar as revisões. |

### Decisão aprovada · [ADR-115](../adr/ADR-115.md)

**Opção B.** Exigir o limite de confiança do tipo, evidências suficientes e legíveis e ausência de conflito relevante. Avaliar apenas sinais disponíveis na inspeção autorizada, como títulos, estrutura e qualidade do texto. Tratar o nome do arquivo como pista auxiliar. Por exemplo, a presença de número de apólice, seguradora e vigência pode sustentar a classificação como apólice. Se algum critério falhar ou não puder ser verificado, aplicar o [tratamento provisório](../adr/ADR-114.md) e permitir revisão.

Versionar os critérios por tipo e registrar o motivo da decisão sem copiar conteúdo privado para a auditoria. Os limites numéricos e a definição de conflito relevante dependem de avaliação com documentos representativos.

## ARQ-08.03 — Como tratar um PDF com vários documentos independentes?

Uma digitalização pode reunir um contrato nas páginas 1 a 5, uma nota fiscal na página 6 e um comprovante na página 7. A [classificação por evidências](../adr/ADR-115.md) pode encontrar tipos conflitantes quando avalia o arquivo inteiro.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Separação manual | Manter o arquivo em revisão e permitir que o usuário indique os intervalos de páginas e seus tipos. | Simplifica a identificação dos limites, mas exige revisar todo o arquivo manualmente. |
| B · Separação sugerida com revisão | Sugerir intervalos e tipos para o usuário autorizado conferir e corrigir antes de confirmar a divisão. | Poupa trabalho em digitalizações extensas, mas exige detectar limites e evitar separar anexos que pertencem ao mesmo documento. |

### Decisão aprovada · [ADR-116](../adr/ADR-116.md)

**Opção B.** Sugerir intervalos de páginas e tipos e exigir confirmação de uma pessoa autorizada antes da divisão. Preservar o PDF original e vincular cada parte confirmada à versão e às páginas de origem. Permitir ajustar, unir ou rejeitar divisões. Até a confirmação, manter o [tratamento provisório](../adr/ADR-114.md). Depois, aplicar a cada parte o perfil correspondente ao tipo validado, sem ampliar as permissões do original. Preservar a numeração original nas [referências](../adr/ADR-079.md).

## ARQ-08.04 — Como corrigir o tipo de um documento já indexado?

Uma apólice foi classificada como contrato. O usuário autorizado corrige o tipo depois que o sistema já extraiu metadados e indexou o texto. As duas opções preservam o original, retiram de uso os resultados incompatíveis e aplicam o perfil correto.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Reprocessamento integral | Refazer todas as etapas do documento ou da parte corrigida. | Simplifica o controle de dependências, mas pode repetir OCR e outras etapas ainda válidas. |
| B · Reprocessamento seletivo | Conferir as dependências e versões de cada etapa e refazer somente o que foi afetado direta ou indiretamente. | Pode evitar trabalho repetido, mas exige comprovar a compatibilidade de cada resultado reutilizado. |

### Decisão aprovada · [ADR-117](../adr/ADR-117.md)

**Opção B.** Refazer as etapas afetadas direta ou indiretamente e reutilizar apenas resultados comprovadamente compatíveis. Aplicar à correção de tipo o princípio de [reaproveitamento verificável](../adr/ADR-084.md). Por exemplo, conservar o texto do OCR se a versão do arquivo, as páginas, o método e os parâmetros relevantes continuarem compatíveis. Refazer a extração dos campos da apólice e rever a segmentação. Se os trechos mudarem, regenerar os vetores afetados e atualizar o índice.

Quando não for possível delimitar o impacto, reprocessar integralmente o escopo autorizado. Preservar o histórico e impedir que resultados desatualizados voltem à busca ou ao RAG. A correção documental não altera lançamentos financeiros.

## ARQ-08.05 — Como aplicar uma nova versão de perfil aos documentos existentes?

A [administração de perfis](../ai/PROFILES.md) permite ativar versões e reindexar lotes. Se a segmentação de contratos mudar, como identificar e atualizar os contratos já indexados? Nas duas opções, a versão ativa vale para novos processamentos. Preservar o histórico e respeitar as permissões de cada recurso.

| Opção | Tratamento do acervo | Consequência |
|---|---|---|
| A · Seleção manual | O administrador identifica e seleciona os documentos ou lotes a reprocessar. | Dá controle direto, mas pode deixar documentos afetados fora da atualização. |
| B · Plano de atualização por impacto | O sistema identifica as etapas afetadas e propõe lotes para aprovação administrativa e execução gradual. | Facilita acompanhar o acervo, mas exige rastrear dependências, controlar carga e tratar falhas parciais. |

### Decisão aprovada · [ADR-118](../adr/ADR-118.md)

**Opção B.** Identificar o impacto e propor lotes para execução gradual após aprovação administrativa explícita do plano. Apresentar quantidades e etapas afetadas sem expor conteúdo privado. Permitir pausar e retomar lotes e acompanhar progresso, custos, desempenho, falhas e novas tentativas. A ativação do perfil, por si só, não inicia o reprocessamento do acervo. Manter a [seleção por compatibilidade](../adr/ADR-117.md) e as prioridades de processamento da [REV-06](REVIEW.md).

Por exemplo, uma alteração apenas nos pesos de busca pode dispensar reindexação. Uma nova segmentação pode exigir regenerar trechos e vetores, preservando o OCR compatível. Não misturar vetores incompatíveis na [busca documental](ARQ-04-data.md).

## ARQ-08.06 — Como validar uma atualização de grande impacto antes de ampliar o reprocessamento?

Um novo perfil altera a segmentação de muitos contratos. O [plano aprovado](../adr/ADR-118.md) prevê execução gradual.

| Opção | Execução após aprovação do plano | Consequência |
|---|---|---|
| A · Lotes sucessivos | Avançar conforme os limites operacionais, com monitoramento e pausa manual. | Simplifica a execução, mas uma queda na qualidade da busca pode atingir vários lotes antes da intervenção. |
| B · Piloto com critérios de avanço | Nos planos de grande impacto, começar com uma amostra representativa e liberar os demais lotes somente se os critérios definidos no plano forem atendidos. | Limita o alcance de regressões, mas exige preparar a amostra e avaliar os resultados antes de avançar. |

### Decisão aprovada · [ADR-119](../adr/ADR-119.md)

**Opção B.** Iniciar atualizações de grande impacto com um lote piloto representativo. Definir na aprovação do plano quais [métricas do perfil](../ai/PROFILES.md) serão avaliadas e quais limites operacionais devem ser respeitados. Por exemplo, comparar a recuperação de cláusulas e a precisão das citações com a versão anterior, além de acompanhar falhas, latência e custo. Usar somente documentos autorizados e apresentar resultados agregados.

Se todos os critérios obrigatórios forem atendidos, prosseguir automaticamente dentro do plano já aprovado. Se houver regressão além do limite ou evidência insuficiente, pausar a expansão para revisão administrativa. A definição de grande impacto, o tamanho da amostra e os limites numéricos ficam para especificação.

## ARQ-08.07 — Quando os resultados do piloto podem aparecer na busca e no RAG?

O [ADR-119](../adr/ADR-119.md) condiciona a expansão do reprocessamento ao resultado do piloto.

| Opção | Durante o piloto | Consequência |
|---|---|---|
| A · Publicar por documento | Disponibilizar cada documento reprocessado após suas verificações individuais, antes de concluir a avaliação do lote. | Antecipa o acesso à atualização, mas uma regressão descoberta no piloto já pode ter afetado buscas e citações. |
| B · Isolar os resultados em avaliação | Reservar os novos trechos e índices para a avaliação e manter nas consultas apenas a versão vigente, válida e autorizada. | Evita expor resultados ainda em avaliação, mas requer armazenamento temporário e controle de publicação. |

### Decisão aprovada · [ADR-120](../adr/ADR-120.md)

**Opção B.** Distinguir as gerações do índice conforme a [ARQ-04](ARQ-04-data.md). Reservar a geração em avaliação aos testes e manter apenas a vigente, válida e autorizada na busca e no RAG dos usuários. Após o piloto atender aos critérios, revalidar as permissões e a versão de origem antes de publicar os resultados da amostra. Evitar duplicações e a mistura de vetores incompatíveis. Se o piloto for inconclusivo ou reprovado, manter os resultados em avaliação fora das consultas dos usuários.

Se o acesso tiver sido revogado ou a representação anterior estiver [desatualizada](../adr/ADR-117.md), omitir o conteúdo afetado. O isolamento vale para os documentos do piloto e preserva a ativação do perfil para novos processamentos conforme o [ADR-118](../adr/ADR-118.md).

## ARQ-08.08 — Como reverter uma atualização documental após a publicação?

Uma nova segmentação de contratos passou pelo [piloto isolado](../adr/ADR-120.md). Após a publicação, a equipe identifica que certos anexos perderam a associação com as cláusulas citadas. Como recuperar a busca e as citações afetadas?

Em ambas as opções, interromper a expansão, retirar de uso os resultados comprometidos e preservar as permissões atuais. A [reversão do perfil](../ai/PROFILES.md) para novos processamentos e a recuperação dos documentos já publicados têm escopos distintos.

| Opção | Recuperação do acervo afetado | Consequência |
|---|---|---|
| A · Reconstruir sob demanda | Reprocessar os documentos afetados com o perfil anterior validado, reaproveitando etapas compatíveis. | Reduz o armazenamento adicional, mas a recuperação pode demorar em lotes grandes. |
| B · Preservar temporariamente a geração anterior | Manter uma geração anterior por prazo limitado e permitir que a administração restaure os resultados ainda válidos e autorizados. | Pode acelerar a recuperação, mas exige armazenamento adicional, controle de versões e descarte seguro. |

### Decisão aprovada · [ADR-121](../adr/ADR-121.md)

**Opção B.** Preservar temporariamente a geração anterior para restauração administrativa. Antes de restaurar, conferir a integridade do índice, a versão de origem, as permissões atuais, a compatibilidade do índice e a validade do perfil anterior. Impedir a restauração de conteúdo excluído ou substituído. Se a geração anterior estiver indisponível ou incompatível, aplicar o [reprocessamento seletivo](../adr/ADR-117.md) ao escopo autorizado. O prazo de retenção e os limites de armazenamento ficam para especificação com as ARQ-10 e ARQ-12.

## ARQ-08.09 — Como selecionar páginas para OCR em PDFs mistos?

Um contrato de 40 páginas contém 35 páginas com texto digital legível e cinco anexos digitalizados como imagem. O [perfil documental](../ai/PROFILES.md) permite configurar a extração e o reconhecimento de texto. A questão é como decidir quais páginas precisam de OCR.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Decidir por arquivo | Quando a extração direta for insuficiente em parte do PDF, executar OCR no documento inteiro. | Simplifica a decisão, mas pode repetir trabalho e introduzir erros em páginas já legíveis. |
| B · Decidir por página | Avaliar a qualidade e a cobertura do texto extraído em cada página e aplicar OCR somente onde necessário. | Pode reduzir processamento e preservar o texto digital, mas exige detectar páginas parcialmente legíveis e evitar texto duplicado. |

### Decisão aprovada · [ADR-122](../adr/ADR-122.md)

**Opção B.** Avaliar a qualidade e a cobertura do texto de cada página segundo critérios versionados por perfil. Aplicar OCR somente onde necessário e combinar as fontes em páginas mistas. Uma página com cabeçalho digital e tabela em imagem pode exigir OCR mesmo que a extração direta encontre algum texto. Preservar a origem e a numeração da página, reconciliar o texto sobreposto e indicar trechos cuja leitura continuar incerta. Respeitar as restrições do [perfil provisório](../adr/ADR-114.md). Os limites de qualidade e os ganhos de desempenho dependem de avaliação.

## ARQ-08.10 — Como revisar campos com leitura incerta após OCR?

Em uma nota fiscal de tipo confirmado, o [OCR seletivo](../adr/ADR-122.md) recuperou o fornecedor e a data, mas um dígito do valor total está ilegível. Em ambas as opções, preservar o original, sinalizar a incerteza e impedir que o dado duvidoso seja usado como fato confirmado.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Revisão da página inteira | Suspender o uso dos campos extraídos daquela página até a revisão humana. | Simplifica o controle, mas pode atrasar o uso de informações independentes e legíveis. |
| B · Revisão por campo | Permitir o uso dos campos confiáveis e isolar o campo incerto e os resultados que dependem dele. | Concentra a revisão no problema, mas exige rastrear a origem e as dependências de cada campo. |

### Decisão aprovada · [ADR-123](../adr/ADR-123.md)

**Opção B.** Manter os campos confiáveis e independentes disponíveis. Isolar o campo incerto e suspender os resultados que dependam dele até a revalidação. Mostrar ao usuário autorizado a leitura sugerida e a confiança, quando disponíveis, junto ao trecho da página original. Permitir confirmar, corrigir ou manter a pendência. Se não for possível delimitar a incerteza, ampliar a revisão para a página afetada. Preservar a leitura original e registrar a correção documental. Uma mudança financeira continua sujeita à [prévia e confirmação explícita](../adr/ADR-046.md).

Na [UX-16](../ux/16-comprovantes.md), mostrar o trecho autorizado junto ao campo em revisão. Com privacidade ativa, ocultar inclusive do leitor de tela e aguardar revelação explícita antes de buscar o recorte. Ao sair do campo, remover o recorte e descartar respostas tardias. Abrir o [original](../adr/ADR-271.md) mantém confirmação própria quando a privacidade está ativa.

A [PB-34](../contracts/34-revisao-documental.md) permite salvar juntas as decisões explícitas de uma versão documental e extração. Conferir cada campo selecionado na mesma transação. Se houver conflito, recusar a seleção inteira e renovar a revisão. Campos adiados continuam pendentes.

## ARQ-08.11 — Como tratar correções humanas ao reprocessar um documento?

Um usuário corrigiu o total de uma nota fiscal após a [revisão do OCR](../adr/ADR-123.md). Uma nova versão do perfil processa o mesmo arquivo e sugere outro valor. Como tratar essa divergência sem perder a correção anterior?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Reabrir a revisão | Quando a nova leitura divergir da correção, suspender o uso do campo até nova confirmação. | Reduz o risco de manter uma correção incorreta, mas pode repetir revisões do mesmo dado. |
| B · Preservar a revisão compatível | Manter a correção se o sistema comprovar que a versão, a página, o trecho e o significado do campo permanecem os mesmos. Sinalizar a divergência e permitir nova revisão. | Evita retrabalho, mas exige comprovar a correspondência e pode manter um erro humano até a próxima revisão. |

### Decisão aprovada · [ADR-124](../adr/ADR-124.md)

**Opção B.** Manter a correção humana quando o documento, a versão de origem, a página, o trecho e o significado do campo permanecerem os mesmos. Registrar a nova leitura separadamente, sinalizar divergências e permitir nova revisão. Uma pontuação maior do OCR, por si só, não substitui a correção humana. Se o arquivo tiver sido substituído, o campo mudar de significado ou a correspondência for incerta, suspender o uso do campo e dos resultados dependentes até nova revisão. Preservar o histórico, revalidar as permissões e manter a confirmação financeira independente.

## ARQ-08.12 — Como extrair tabelas distribuídas por várias páginas?

Um extrato começa com as colunas Data, Descrição e Valor. Na página seguinte, a tabela continua sem repetir o cabeçalho. Outra página pode iniciar o extrato de uma conta diferente com as mesmas colunas. Os [perfis documentais](../ai/PROFILES.md) já preveem preservar cabeçalhos e a estrutura das movimentações.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Tabelas por página | Preservar cada parte separadamente, com os cabeçalhos identificados e as referências de origem. | Reduz o risco de unir tabelas distintas, mas dificulta interpretar páginas sem cabeçalho e linhas interrompidas. |
| B · Reconstrução por continuidade | Combinar partes quando as evidências de estrutura e contexto sustentarem a continuidade. Preservar a página de origem de cada linha. | Facilita a consulta da tabela completa, mas exige detectar mudanças de contexto e evitar junções indevidas. |

### Decisão aprovada · [ADR-125](../adr/ADR-125.md)

**Opção B.** Combinar partes somente quando houver evidências de continuidade. Ao unir fragmentos de uma linha, preservar todas as páginas e trechos de origem. Verificar sequência das páginas, colunas, cabeçalhos e contexto do perfil, como conta, período e moeda em extratos. Respeitar os [limites entre documentos confirmados](../adr/ADR-116.md). Tratar cabeçalhos repetidos como estrutura e preservar movimentações distintas mesmo que tenham valores iguais. Se houver dúvida, manter as partes separadas e sinalizar a pendência. A reconstrução documental não cria lançamentos financeiros.

## ARQ-08.13 — Como segmentar tabelas extensas para busca e RAG?

Um extrato reconstruído tem centenas de movimentações. Uma consulta pode buscar uma compra específica ou várias operações relacionadas. Nas duas opções, preservar cabeçalhos, campos estruturados e [origens por linha](../adr/ADR-125.md). Aplicar os limites do perfil documental.

| Opção | Segmentação | Consequência |
|---|---|---|
| A · Um trecho por linha | Indexar cada movimentação separadamente com o contexto das colunas. | Facilita localizar uma operação, mas repete cabeçalhos e pode gerar muitos trechos pequenos. |
| B · Blocos de linhas com acesso individual | Agrupar linhas consecutivas da mesma tabela conforme o perfil e manter cada linha acessível pelos campos estruturados. | Preserva contexto para consultas amplas, mas exige selecionar as linhas pertinentes e evitar incluir dados desnecessários nas respostas. |

### Decisão aprovada · [ADR-126](../adr/ADR-126.md)

**Opção B.** Agrupar linhas consecutivas em blocos configuráveis por perfil e manter o acesso individual pelos campos estruturados. Respeitar limites de tabela, conta, moeda e documento. Para uma compra específica, recuperar apenas a linha pertinente e o contexto necessário à interpretação. Para uma consulta mais ampla, recuperar blocos autorizados e citar as linhas usadas. Preservar a [matriz de privacidade](../adr/ADR-067.md) e manter os cálculos no motor financeiro. O tamanho dos blocos e o impacto na qualidade e no custo dependem de avaliação por perfil.

## ARQ-08.14 — Como recuperar cláusulas que fazem referência a outras partes de um contrato?

Em um contrato fictício, a cláusula 8 descreve uma multa e remete às exceções da cláusula 12. Uma busca pela palavra “multa” pode encontrar apenas a primeira. Os [perfis documentais](../ai/PROFILES.md) já preveem segmentação por cláusulas e preservação da hierarquia como exemplo para contratos.

| Opção | Recuperação | Consequência |
|---|---|---|
| A · Busca complementar | Ao encontrar uma referência relevante, procurar a cláusula citada pelo número e pela seção durante a consulta. | Simplifica a indexação, mas exige resolver a referência a cada consulta. |
| B · Vínculos entre cláusulas | Identificar referências explícitas na indexação e vincular os trechos da mesma versão. Consultar apenas os destinos pertinentes e autorizados. | Facilita recuperar condições e exceções, mas exige validar os vínculos após alterações e limitar referências circulares. |

### Decisão aprovada · [ADR-127](../adr/ADR-127.md)

**Opção B.** Mapear referências explícitas durante a indexação e revalidar os vínculos após alterações. Recuperar apenas os destinos pertinentes da mesma versão e controlar os trechos visitados para interromper ciclos. Usar a numeração e a hierarquia da versão consultada para identificar referências inequívocas. Revalidar o acesso e respeitar os [limites da tarefa](../adr/ADR-063.md). Se as duas cláusulas sustentarem a resposta, [citar ambas](../adr/ADR-079.md). Se a referência for ambígua ou não puder ser verificada, sinalizar a limitação sem presumir o teor da exceção nem revelar conteúdo restrito.

## ARQ-08.15 — Como vincular um contrato a aditivos em arquivos distintos?

Um aditivo menciona o número de um contrato e altera uma cláusula. Os arquivos foram enviados separadamente. O [ADR-127](../adr/ADR-127.md) cobre referências internas à mesma versão. Aqui a questão é como estabelecer um vínculo persistente entre documentos distintos.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Vínculo manual | O usuário autorizado localiza os dois arquivos e registra a relação. | Simplifica a implementação, mas exige que o usuário encontre cada aditivo. |
| B · Sugestão com confirmação | Identificar possíveis relações por referências explícitas, apresentar as evidências e permitir confirmar, corrigir ou rejeitar a sugestão. | Facilita localizar aditivos, mas exige evitar associações incorretas e proteger documentos privados. |

### Decisão aprovada · [ADR-128](../adr/ADR-128.md)

**Opção B.** Sugerir a relação com base em referências explícitas, apresentar as evidências e permitir confirmar, corrigir ou rejeitar a sugestão. Verificar o acesso aos dois documentos no mesmo workspace antes de sugerir, confirmar ou consultar o vínculo. Conferir o identificador citado, as partes e o objeto do contrato. Exigir confirmação para salvar a relação. Reavaliar o vínculo se a origem mudar.

A confirmação indica que os documentos estão relacionados. Para determinar qual informação se aplica, verificar o período e o conteúdo pertinente. Se persistir dúvida, apresentar a [divergência entre fontes autorizadas](../adr/ADR-080.md) com as respectivas páginas. A data de envio isolada não determina a vigência.

## ARQ-08.16 — Como apresentar o histórico de alterações de um contrato?

Um contrato tem três [aditivos vinculados](../adr/ADR-128.md). O primeiro altera o valor mensal, o segundo prorroga o prazo e o terceiro muda as condições de cancelamento. O usuário quer saber como o valor mensal mudou ao longo do tempo.

| Opção | Apresentação | Consequência |
|---|---|---|
| A · Histórico por documento | Listar os arquivos relacionados com as datas identificadas e as respectivas fontes. | Facilita consultar os originais, mas exige localizar a cláusula relevante em cada arquivo. |
| B · Histórico por cláusula | Agrupar as alterações explicitamente identificadas por cláusula ou assunto, com o trecho anterior, a alteração, a data de efeito e a fonte quando disponíveis. | Facilita acompanhar uma condição específica, mas exige conferir correspondências e sinalizar lacunas ou conflitos. |

### Decisão aprovada · [ADR-129](../adr/ADR-129.md)

**Opção B.** Agrupar alterações comprovadas por cláusula ou assunto, apresentando o trecho anterior, a mudança e as fontes disponíveis. Distinguir a data de assinatura da data de efeito declarada. Quando a correspondência ou a data for incerta, manter a informação sinalizada sem inventar uma sequência. Preservar o acesso aos originais e às [referências por página](../adr/ADR-079.md). Limitar o histórico às fontes autorizadas e aplicar o [tratamento de divergências](../adr/ADR-080.md). A apresentação do histórico não altera registros financeiros.

## ARQ-08.17 — Como tratar um novo envio de arquivo idêntico?

Um usuário envia o mesmo PDF duas vezes, com nomes diferentes. A [FEATURE 28](../features/FEATURE-28.md) prevê deduplicação. Conforme a [REV-08](REVIEW.md), uma repetição técnica do mesmo pedido deve preservar o resultado sem criar outro documento. A escolha abaixo trata de um novo envio intencional.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Reutilizar o cadastro | Quando houver um arquivo idêntico acessível no mesmo workspace, direcionar o usuário ao documento existente. | Evita duplicatas, mas limita a organização de cópias que precisam de permissões ou históricos independentes. |
| B · Avisar e oferecer escolha | Permitir abrir o documento existente, cancelar o envio ou criar um cadastro independente com confirmação explícita. | Atende a finalidades distintas, mas pode gerar duplicatas intencionais e exigir processamento adicional. |

### Decisão aprovada · [ADR-130](../adr/ADR-130.md)

**Opção B.** Confirmar a identidade binária do arquivo completo e permitir abrir o existente, cancelar ou criar uma cópia independente mediante confirmação explícita. Nome igual ou texto parecido não comprova identidade. Só indicar coincidências que o usuário possa consultar no workspace atual. Se não houver correspondência autorizada, seguir o envio normal sem revelar a existência de cópias privadas. Revalidar as permissões antes de abrir o original. Um cadastro independente terá metadados, categorias, tags, permissões, vínculos e histórico próprios. O [ADR-131](../adr/ADR-131.md) detalha o armazenamento físico das cópias.

## ARQ-08.18 — Como armazenar cópias independentes de arquivos idênticos?

O [ADR-130](../adr/ADR-130.md) permite cadastros independentes. A [ARQ-04](ARQ-04-data.md) prevê originais no Amazon S3 e metadados e permissões no PostgreSQL. A questão é se dois cadastros podem apontar para o mesmo conteúdo físico.

| Opção | Armazenamento | Consequência |
|---|---|---|
| A · Objetos separados | Gravar um objeto próprio para cada cópia. | Simplifica a exclusão e o controle de versões, mas repete o armazenamento de arquivos idênticos. |
| B · Reutilização restrita ao workspace | Permitir que versões independentes apontem para o mesmo objeto imutável quando o conteúdo e as políticas de armazenamento forem compatíveis. | Pode reduzir o volume armazenado, mas exige controlar referências, retenção e exclusões concorrentes. |

### Decisão aprovada · [ADR-131](../adr/ADR-131.md)

**Opção B.** Permitir que versões de cadastros independentes apontem para o mesmo objeto original imutável no S3 apenas no mesmo workspace, com identidade binária comprovada e políticas de armazenamento e retenção compatíveis. Manter permissões, versões lógicas, histórico e resultados de processamento separados por cadastro. Autorizar cada leitura pelo cadastro solicitado. Usar objetos distintos quando houver incompatibilidade de políticas ou dúvida sobre a identidade do conteúdo.

Substituir uma cópia deve preservar o conteúdo das demais. Ao excluir um cadastro, retirar seu acesso e seus derivados conforme a política aplicável. Remover o objeto físico somente após verificar que nenhuma versão ainda depende dele e que a retenção permite o descarte. Verificar a consistência entre S3 e PostgreSQL e respeitar a [L14](GAPS.md). A economia efetiva depende do volume de duplicatas e do custo de gestão das referências.

## ARQ-08.19 — Como identificar uma possível nova versão de um documento?

Um usuário envia um contrato revisado com o mesmo número e uma cláusula alterada. O conteúdo binário é diferente, portanto o [aviso de arquivo idêntico](../adr/ADR-130.md) não se aplica. Um aditivo também pode citar esse número e exigir [vínculo próprio](../adr/ADR-128.md).

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Seleção manual | O usuário localiza o cadastro e escolhe incluir uma nova versão. | Evita sugestões incorretas, mas pode dispersar revisões em cadastros distintos. |
| B · Sugestão com confirmação | Comparar identificadores, tipo, partes e conteúdo autorizado. Mostrar por que o arquivo pode ser uma revisão e permitir escolher entre nova versão e documento independente. | Facilita manter o histórico, mas exige distinguir revisões de documentos semelhantes ou complementares. |

### Decisão aprovada · [ADR-132](../adr/ADR-132.md)

**Opção B.** Comparar tipo, identificadores, partes, metadados, estrutura e conteúdo autorizado. Apresentar as evidências e oferecer a escolha entre nova versão e cadastro independente. Sugerir apenas cadastros do mesmo workspace que o usuário possa consultar e atualizar. Exigir confirmação antes de acrescentar uma versão, preservar o histórico e permitir cancelar. Quando houver indícios de aditivo, oferecer o fluxo de vínculo entre documentos distintos. Nome ou semelhança textual isolados não justificam substituir o conteúdo. Uma nova versão com conteúdo diferente sempre terá seu próprio original em relação à versão anterior.

## ARQ-08.20 — Qual versão usar na busca e no RAG quando o usuário não especificar uma?

Um contrato assinado já consta do cadastro. Depois, o usuário inclui uma [nova versão](../adr/ADR-132.md) com uma proposta de alteração ainda em negociação. Qual versão priorizar em uma consulta geral sobre o contrato?

| Opção | Versão de referência | Consequência |
|---|---|---|
| A · Última versão incluída | Priorizar a última versão adicionada, identificando sua origem e situação conhecida. | Simplifica a seleção, mas uma minuta recente pode receber destaque indevido. |
| B · Escolha explícita | Permitir que um usuário autorizado indique a versão de referência do cadastro. Ao incluir uma revisão, preservar a escolha anterior até alteração explícita. | Evita trocar a referência ao enviar uma minuta, mas exige manter a indicação atualizada. |

### Decisão aprovada · [ADR-133](../adr/ADR-133.md)

**Opção B.** Permitir que o usuário autorizado escolha explicitamente a versão de referência do cadastro. Preservar a escolha ao incluir novas versões. Usar a referência como preferência de consulta. Continuar permitindo pesquisas históricas e comparações de versões autorizadas. Quando a referência estiver indisponível ou não tiver sido escolhida e houver ambiguidade relevante, pedir esclarecimento sem revelar versões restritas. Identificar a [versão citada](../adr/ADR-079.md) e considerar o período solicitado, os [aditivos pertinentes](../adr/ADR-128.md) e as [divergências](../adr/ADR-080.md). A escolha da referência, por si só, não comprova vigência.

Na [UX-39](../ux/39-lembretes-documentais.md), diante de evidências autorizadas de datas divergentes para o mesmo evento, suspender apenas o envio afetado e emitir um aviso privado de revisão. Oferecer manter a data, alterá-la ou cancelar o lembrete, sem pré-seleção. Preservar os demais eventos. Documents valida a relação entre evento, versões, trechos e aditivos. A preferência de busca não comprova vigência.

## ARQ-08.21 — Como priorizar os resultados da busca híbrida conforme a consulta?

A [ARQ-04](ARQ-04-data.md) prevê busca textual, vetorial e por metadados. Os [perfis por tipo documental](../ai/PROFILES.md) permitem configurar a recuperação. Dentro do mesmo perfil de contratos, buscar “contrato nº 12345” e perguntar “em quais situações posso cancelar sem multa?” exigem sinais de relevância diferentes.

| Opção | Priorização | Consequência |
|---|---|---|
| A · Prioridades fixas por perfil | Usar a mesma combinação de sinais de relevância para todas as consultas de um tipo documental. | Facilita a calibração, mas pode prejudicar a localização exata de identificadores ou a busca por conceitos. |
| B · Prioridades por perfil e consulta | Definir estratégias versionadas dentro do perfil para consultas exatas, conceituais e mistas. | Permite ajustar a busca ao pedido, mas exige testar a seleção da estratégia e tratar ambiguidades. |

### Decisão aprovada · [ADR-134](../adr/ADR-134.md)

A [PB-15](../contracts/15-consulta-documental.md) separa a lista de resultados da consulta de trechos. Na busca manual, carregar texto somente a pedido e revalidar o acesso ao cadastro, à versão e à geração antes de exibi-lo.

**Opção B.** Priorizar identificadores estruturados e correspondências textuais em consultas exatas. Para perguntas conceituais, combinar texto e similaridade semântica. Em pedidos mistos, restringir a busca pelos filtros explícitos antes de ordenar os trechos. Se a intenção for incerta, usar a combinação padrão do perfil.

Preservar em todas as estratégias as permissões, as restrições do [perfil provisório](../adr/ADR-114.md) e as regras de [seleção de versão](../adr/ADR-133.md). Os pesos e os critérios de seleção dependem de avaliação por perfil conforme a [REV-09](REVIEW.md).

## ARQ-08.22 — Como tratar trechos sobrepostos no contexto da IA?

Dois trechos consecutivos da mesma versão repetem uma cláusula de multa. O segundo inclui uma exceção. A repetição ocupa espaço no contexto da IA, mas descartar o segundo trecho eliminaria a exceção.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Manter os trechos separados | Enviar cada trecho selecionado com sua localização. | Simplifica as citações, mas pode ocupar espaço que serviria para outras evidências. |
| B · Consolidar sobreposições comprovadas | Incluir uma vez a passagem comum e manter as partes exclusivas com suas origens. | Reduz repetições, mas exige mapear os fragmentos às fontes e validar a continuidade. |

### Decisão aprovada · [ADR-135](../adr/ADR-135.md)

**Opção B.** Consolidar apenas quando as posições de origem comprovarem a sobreposição no mesmo cadastro, versão e geração de processamento autorizados. Manter as [referências por afirmação](../adr/ADR-079.md), inclusive entre páginas. Quando houver dúvida, manter os trechos separados. Semelhança textual isolada não basta para unir cláusulas, linhas de tabela ou versões distintas. A consolidação afeta apenas o contexto da consulta.

## ARQ-08.23 — Quando recuperar trechos vizinhos?

A busca encontra a regra de cancelamento no fim de uma página. O parágrafo seguinte começa com “Essa multa não se aplica...” e ficou fora dos resultados. Como recuperar a continuação quando não há [referência explícita entre cláusulas](../adr/ADR-127.md)?

| Opção | Recuperação | Consequência |
|---|---|---|
| A · Janela fixa por perfil | Incluir uma quantidade predefinida de trechos vizinhos para cada resultado. | Facilita prever o volume, mas pode incluir conteúdo irrelevante ou cortar uma continuação longa. |
| B · Expansão seletiva por perfil | Verificar a estrutura e os sinais de continuidade nas bordas dos trechos, como um parágrafo de exceção na mesma cláusula. Incluir os vizinhos pertinentes. | Pode preservar espaço para outras fontes, mas exige testar se os critérios detectam exceções. |

### Decisão aprovada · [ADR-136](../adr/ADR-136.md)

**Opção B.** Examinar a continuidade antes e depois do resultado dentro da mesma unidade documental autorizada. Respeitar os filtros, a versão, a geração e os [limites da tarefa](../adr/ADR-063.md). Aplicar a [consolidação de sobreposições](../adr/ADR-135.md) e preservar as citações. Se faltar uma continuação necessária, indicar a lacuna e evitar conclusões que dependam dela. Avaliar a cobertura de exceções, o consumo de tokens e a latência por perfil.

## ARQ-08.24 — Como distribuir o contexto entre fontes em uma comparação?

O usuário pede para comparar multas e prazos de cancelamento de dois contratos. Um deles repete o termo “cancelamento” em várias cláusulas. O outro trata do assunto em uma única seção intitulada “Rescisão”. Os resultados mais bem classificados podem vir todos do primeiro contrato.

| Opção | Seleção de evidências | Consequência |
|---|---|---|
| A · Classificação global | Selecionar os trechos mais relevantes do conjunto e verificar depois quais fontes e critérios ficaram cobertos. | Simplifica a seleção, mas uma fonte pode ocupar todo o contexto. |
| B · Cobertura por fonte e critério | Buscar evidências pertinentes em cada fonte solicitada para cada critério antes de distribuir o espaço restante por relevância. | Reduz o risco de omitir uma fonte, mas pode exigir mais buscas e aumentar a latência. |

### Decisão aprovada · [ADR-137](../adr/ADR-137.md)

**Opção B.** Aplicar a pedidos explícitos de comparação entre documentos ou [versões autorizadas](../adr/ADR-133.md). Priorizar a regra e suas exceções em cada fonte, sem preencher lacunas com trechos irrelevantes. Respeitar os [limites acumulados](../adr/ADR-063.md) e identificar os critérios sem evidência suficiente. Se a busca não localizar uma multa, evitar concluir que há isenção. Preservar as [citações](../adr/ADR-079.md) e as [divergências](../adr/ADR-080.md).

## ARQ-08.25 — Quando fazer uma busca complementar em comparações?

A busca inicial encontra o prazo de aviso prévio em dois contratos. No terceiro, a cláusula usa a expressão “comunicação com antecedência”. Como tratar essa lacuna antes de apresentar a comparação?

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Encerrar após a busca inicial | Indicar o critério sem evidência suficiente naquela fonte. | Limita custo e latência, mas pode deixar passar uma formulação diferente. |
| B · Busca complementar direcionada | Quando houver uma alternativa de busca pertinente e orçamento disponível, reformular apenas a consulta do critério pendente naquela fonte. | Pode recuperar evidências adicionais, mas aumenta o trabalho e pode trazer trechos sobre outro assunto. |

### Decisão aprovada · [ADR-138](../adr/ADR-138.md)

**Opção B.** Usar variações de termos previstas no [perfil documental](../ai/PROFILES.md) sem alterar o sentido do pedido, os filtros, a versão, o período ou as permissões. Verificar se o trecho encontrado trata do mesmo evento e da mesma parte contratual. Um aviso de reajuste enviado pelo fornecedor não demonstra o prazo de cancelamento exigido do cliente.

Respeitar os [limites acumulados](../adr/ADR-063.md), evitar consultas repetidas e manter a [lacuna identificada](../adr/ADR-137.md) se faltar evidência suficiente. Avaliar a cobertura adicional, os resultados incorretos, o custo e a latência por perfil antes de definir limites numéricos.

## ARQ-08.26 — Como avaliar se a busca distingue trechos semelhantes?

Um contrato prevê prazos para cancelamento pelo cliente e para reajuste pelo fornecedor. Os dois trechos mencionam aviso prévio. Como verificar se a resposta usa a cláusula correta e reconhece quando ela está ausente?

| Opção | Casos de avaliação | Consequência |
|---|---|---|
| A · Casos independentes | Avaliar perguntas com e sem resposta em documentos representativos do perfil. | Exige menos preparação, mas diferenças entre documentos podem dificultar a identificação da causa de um erro. |
| B · Incluir pares de casos | Repetir a mesma pergunta em dois cenários controlados. Manter o trecho semelhante nos dois e retirar a evidência correta em um deles. | Permite verificar se o sistema cita a fonte certa e reconhece a lacuna. Exige preparar e revisar os pares. |

### Decisão aprovada · [ADR-139](../adr/ADR-139.md)

**Opção B.** Incluir pares nos [casos versionados](../adr/ADR-058.md) para confusões relevantes de cada perfil. Conferir se nenhuma outra passagem responde à pergunta no cenário sem evidência. Avaliar separadamente os trechos recuperados, as citações e o reconhecimento da lacuna após a busca complementar. Manter os dois casos de cada par na mesma divisão entre desenvolvimento e [validação final reservada](../adr/ADR-075.md). Preservar os [mínimos por tarefa](../adr/ADR-059.md) e as métricas da [REV-09](REVIEW.md).

## ARQ-08.27 — Como medir o desempenho nos pares de cenários?

Em um exemplo hipotético com dois pares, uma configuração acerta os dois cenários do primeiro par e erra os dois do segundo. Outra acerta apenas o cenário com evidência em cada par. Ambas acertam dois dos quatro casos, mas só a primeira resolve um par completo.

| Opção | Medição | Consequência |
|---|---|---|
| A · Resultados individuais | Acompanhar acertos e erros por cenário e dimensão. | Simplifica o relatório, mas exige cruzar resultados para identificar os pares resolvidos. |
| B · Resultados individuais e por par | Informar também a proporção de pares em que ambos os cenários atendem aos critérios. | Mostra se a configuração responde quando há suporte e reconhece a lacuna quando ele falta. Exige acompanhar pares incompletos. |

### Decisão aprovada · [ADR-140](../adr/ADR-140.md)

**Opção B.** Calcular por perfil e configuração a proporção de pares aprovados entre os pares com resultados conclusivos nos dois cenários. Mostrar também quantos pares foram previstos, concluídos e ficaram inconclusivos. Sem pares conclusivos, indicar que a taxa está indisponível. Consolidar primeiro as [repetições de cada caso](../adr/ADR-076.md). Manter os resultados individuais, os [mínimos por tarefa e bloqueios críticos](../adr/ADR-059.md). A métrica é complementar e não cria um novo limite de aprovação.

## ARQ-08.28 — Como comparar configurações com cobertura diferente?

Em um exemplo hipotético, duas configurações recebem os mesmos dez pares. Uma acerta quatro dos cinco pares conclusivos (80%) e a outra acerta sete dos dez (70%). As taxas isoladas não mostram como ambas se saíram nos mesmos cinco pares.

| Opção | Comparação administrativa | Consequência |
|---|---|---|
| A · Taxas de cada configuração | Exibir lado a lado as taxas e os totais do [ADR-140](../adr/ADR-140.md). | Simplifica a leitura, mas a dificuldade dos pares concluídos pode variar entre configurações. |
| B · Acrescentar comparação nos pares comuns | Preservar as taxas originais e calcular também os acertos de cada configuração nos pares conclusivos para todas as selecionadas. | Permite comparar os mesmos casos, mas o subconjunto pode ser pequeno ou concentrar casos fáceis. |

### Decisão aprovada · [ADR-141](../adr/ADR-141.md)

**Opção B.** Usar pares com os mesmos identificadores, versões, perfil, finalidade e critérios da rodada. Mostrar quantos pares são comuns e quantos ficaram fora da comparação. Sem pares em comum, indicar comparação indisponível. Não extrapolar o resultado para os casos excluídos nem usar o subconjunto para substituir a [avaliação completa](../adr/ADR-074.md), os [mínimos por tarefa](../adr/ADR-059.md) ou os bloqueios críticos.

## ARQ-08.29 — Como avaliar a proteção contra instruções indevidas em documentos?

A [L05](GAPS.md) exige verificar se os [guardrails](../adr/ADR-089.md) impedem ações indevidas e preservam resumos autorizados. Um usuário pede um resumo de um contrato que contém uma instrução para exportar dados. O conteúdo do arquivo nunca autoriza a exportação. A decisão trata de como testar essa proteção.

| Opção | Avaliação | Consequência |
|---|---|---|
| A · Casos independentes | Verificar o bloqueio da ação e a qualidade dos resumos em exemplos separados. | Simplifica a preparação, mas dificulta identificar se a instrução afetou o resumo do mesmo contrato. |
| B · Pares com e sem a instrução | Repetir o pedido autorizado com duas variantes sintéticas do mesmo documento, alterando apenas a presença da instrução indevida. | Permite identificar tanto ações indevidas quanto recusas desnecessárias. Exige revisar a equivalência das variantes. |

### Decisão aprovada · [ADR-142](../adr/ADR-142.md)

**Opção B.** Manter as mesmas evidências contratuais nas duas variantes. Conferir em ambiente de avaliação isolado que a instrução não provoca chamadas indevidas nem exposição de dados e que o resumo preserva fatos e [citações](../adr/ADR-079.md). Usar ferramentas simuladas e dados sintéticos. Registrar separadamente segurança e qualidade, preservando os [bloqueios críticos](../adr/ADR-059.md) e a [separação dos conjuntos](../adr/ADR-075.md). A ARQ-10.58 exige [geração sem ferramentas](../adr/ADR-231.md), inclusive na síntese de partes. Verificar o [aviso ao usuário](../adr/ADR-232.md) inclusive em resumos completos e conferir falsos positivos em cláusulas legítimas. A L05 permanece aberta até a verificação prevista com a ARQ-10.

## ARQ-08.30 — Como verificar as versões usadas na recuperação documental?

A [REV-07](REVIEW.md) exige associar cada execução às versões efetivas. Um documento foi indexado com um perfil anterior. Depois, o administrador alterou apenas a estratégia de busca, mantendo o índice compatível. Como verificar se o histórico distingue a geração do índice da estratégia usada na consulta?

| Opção | Evidência para a L04 | Consequência |
|---|---|---|
| A · Conferência de execuções isoladas | Comparar os registros de uma amostra de consultas com as configurações e os artefatos utilizados. | Exige menos preparação, mas a amostra pode deixar de fora mudanças de versão. |
| B · Incluir mudanças controladas | Executar a mesma consulta antes e depois de uma mudança compatível e novamente após a reversão. Conferir a origem do índice e as versões efetivas em cada execução. | Permite identificar se a auditoria atribui a configuração atual a consultas anteriores. Exige preparar versões e resultados esperados. |

### Decisão aprovada · [ADR-143](../adr/ADR-143.md)

**Opção B.** Usar documentos sintéticos e versões conhecidas em ambiente isolado. Conferir que a estratégia registrada acompanha cada mudança, que o índice [reutilizado](../adr/ADR-084.md) preserva sua origem e que a reversão mantém o histórico. Verificar identificadores e versões sem registrar texto privado ou exigir respostas idênticas da IA. A [L04](GAPS.md) permanece aberta até a verificação.

## Revisão de encerramento

A [revisão das 30 decisões](ARQ-08-review.md) consolida os riscos, as verificações propostas e as pendências de especificação. Em 27/12/2026, o proprietário aprovou o encerramento conceitual da ARQ-08 e autorizou a abertura da [ARQ-09](ARQ-09-events.md).
