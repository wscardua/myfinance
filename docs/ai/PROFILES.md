# FEATURE 28 e FEATURE 31 — Perfis de processamento documental

**Requisito confirmado · ARQ-08 aprovada conceitualmente** · v1.35 · 30/12/2026 · [Índice](../INDEX.md)

Deverá existir uma capacidade administrativa denominada
Document Processing Profiles.

O administrador deverá conseguir configurar o processamento
e a recuperação das informações conforme a natureza do documento.

Não utilizar uma configuração global única e rígida para todos
os documentos.

## 10.1. Exemplos de estratégias

**Contratos**

- Segmentação por cláusulas, títulos e seções.
- Preservação de hierarquia.
- Recuperação textual e semântica.

**Extratos bancários**

- Segmentação por tabelas e movimentações.
- Preservação dos cabeçalhos.
- Extração de valores e datas.
- Busca estruturada.

**Notas fiscais**

- Cabeçalho, itens, totais e impostos.
- Metadados e campos estruturados.

**Apólices**

- Coberturas, condições, cláusulas e exclusões.

**Imposto de renda**

- Seções, fichas e campos.

**Manuais**

- Capítulos, títulos e subtítulos.

**Certidões**

- Documento completo ou pequenas seções.

**Documentos pessoais**

- Campos estruturados e trechos curtos.

**Documentos genéricos**

- Estratégia adaptativa.

## 10.2. Parâmetros administrativos

**Classificação**

- Tipo e subtipo.
- Critérios de identificação e legibilidade.
- Limite de confiança.
- Critérios para detectar conflito relevante com outros tipos.
- Versão efetiva dos critérios e registro do motivo da decisão sem conteúdo privado.

**Extração**

- Parser.
- OCR.
- Idiomas.
- Reconhecimento de tabelas.

O [OCR seletivo por página](../adr/ADR-122.md) usa critérios versionados de qualidade e cobertura. Em páginas mistas, combinar texto digital e OCR, reconciliar sobreposições e sinalizar leitura incerta. A [revisão por campo](../adr/ADR-123.md) exige rastrear origem, confiança e dependências. Quando a incerteza não puder ser delimitada, ampliar a revisão para a página afetada.

O [ADR-124](../adr/ADR-124.md) exige verificar a correspondência da origem e do significado do campo para preservar uma correção humana após novo OCR.

A [reconstrução entre páginas](../adr/ADR-125.md) considera cabeçalhos, colunas, continuidade das linhas e contexto por tipo. Preservar as origens e manter as partes separadas em caso de dúvida.

**Chunking**

O [ADR-126](../adr/ADR-126.md) agrupa linhas consecutivas em blocos configuráveis por perfil, preservando o acesso individual, os cabeçalhos e os limites de documento, tabela, conta e moeda.

Para contratos, o [ADR-127](../adr/ADR-127.md) exige mapear referências explícitas e inequívocas pela numeração e hierarquia da mesma versão. Para [contratos e aditivos em arquivos distintos](../adr/ADR-128.md), conferir identificador, partes, objeto e cláusulas citadas antes de sugerir uma relação sujeita à confirmação humana. Para o [histórico por cláusula e assunto](../adr/ADR-129.md), distinguir assinatura e data de efeito e preservar os trechos e localizadores das alterações identificadas.

- Estratégia.
- Tamanho-alvo.
- Tamanho máximo.
- Sobreposição.
- Hierarquia.
- Preservação de estrutura.

**Embeddings**

- Provedor.
- Modelo.
- Revisão.
- Normalização.
- Modalidade.
- Dimensionalidade compatível com o modelo.

**Metadados**

A [MD-13](../data-model/13-metadados.md) mantém identidade, permissões, versões e origem em colunas relacionais. Os campos variáveis em JSONB seguem o esquema versionado do perfil documental. Preservar as leituras automáticas e as revisões humanas separadamente.

- Campos obrigatórios.
- Campos opcionais.
- Regras de extração.

**Recuperação**

A [MD-14](../data-model/14-geracoes.md) permite que gerações da mesma versão documental referenciem trechos e vetores imutáveis com compatibilidade comprovada. Restringir o reaproveitamento ao mesmo workspace e cadastro. Preservar a origem e verificar referências e retenção antes do descarte.

Respeitar a [versão de referência](../adr/ADR-133.md) nas consultas gerais e a versão ou o período solicitado nas consultas específicas, sempre com autorização atual. O [ADR-134](../adr/ADR-134.md) define estratégias versionadas por perfil para consultas exatas, conceituais e mistas. Em caso de intenção incerta, aplicar a estratégia padrão do perfil sem relaxar filtros explícitos. O [ADR-135](../adr/ADR-135.md) permite consolidar sobreposições comprovadas no contexto da IA, preservando as partes exclusivas e suas fontes. O [ADR-136](../adr/ADR-136.md) orienta a recuperação seletiva de trechos vizinhos por perfil e exige indicar lacunas relevantes. O [ADR-137](../adr/ADR-137.md) prioriza evidências por fonte e critério em comparações explícitas e exige identificar lacunas. O [ADR-138](../adr/ADR-138.md) permite reformular a consulta apenas para a fonte e o critério pendentes, respeitando o perfil e os limites da tarefa. O [ADR-139](../adr/ADR-139.md) inclui pares de cenários com trechos semelhantes para avaliar a recuperação, a interpretação e as citações com e sem evidência suficiente. O [ADR-140](../adr/ADR-140.md) mantém os resultados individuais e calcula a taxa de acerto sobre os pares conclusivos, com indicação da cobertura. O [ADR-141](../adr/ADR-141.md) acrescenta a comparação nos pares conclusivos comuns às configurações selecionadas. O [ADR-142](../adr/ADR-142.md) separa segurança e qualidade ao avaliar resumos com e sem instruções indevidas. O [ADR-143](../adr/ADR-143.md) prevê verificar as versões da estratégia de busca e a origem do índice após uma mudança controlada e sua reversão.

- Busca textual.
- Busca vetorial.
- Busca estruturada.
- Pesos de relevância quando aplicáveis.
- Top K.
- Filtros.

**Reranking**

- Habilitação.
- Modelo.
- Quantidade de resultados.
- Estratégia.

**Contexto**

- Quantidade de trechos.
- Limite de tokens.
- Preservação de fontes. Manter o vínculo de cada trecho com o documento e a página quando disponível, conforme o [ADR-079](../adr/ADR-079.md).

**Inteligência**

- Prompts especializados.
- Extração inteligente.
- Análise contextual.

**Automações**

- Vencimentos.
- Renovações.
- Vinculação financeira.

**Avaliações**

- Métricas específicas por tipo documental.

Ao sugerir [lembretes documentais](../features/PENDING.md), distinguir a finalidade de cada data conforme o perfil. Vincular a sugestão à versão, à página e ao trecho de origem. Uma data incerta ou sem contexto suficiente exige revisão. A extração não agenda o aviso.

## 10.3. Pipeline adaptativo

```text
Recebimento
→ Inspeção inicial
→ Classificação documental
→ Seleção do perfil e versão
→ Extração e OCR
→ Extração de metadados
→ Segmentação
→ Geração de embeddings
→ Indexação
→ Disponibilização para busca
```

Quando a classificação for incerta, permitir revisão humana e aplicar o tratamento provisório se as políticas de acesso e privacidade permitirem. O [ADR-114](../adr/ADR-114.md) define o perfil provisório versionado com extração de texto, OCR quando necessário e busca textual autorizada até a confirmação do tipo. O [ADR-115](../adr/ADR-115.md) exige que todos os critérios de classificação sejam atendidos antes da aceitação automática. O [ADR-116](../adr/ADR-116.md) exige confirmação humana da divisão sugerida de um PDF antes de aplicar os perfis por parte, mantendo o vínculo com a versão e as páginas originais.

## 10.4. Versionamento

A [sugestão de nova versão de um documento](../adr/ADR-132.md) considera evidências disponíveis conforme o tipo documental. O versionamento do perfil de processamento é independente do histórico do arquivo.

Na [correção do tipo documental](../adr/ADR-117.md), verificar a compatibilidade por etapa e reprocessar integralmente o escopo autorizado se o impacto for indeterminado.

A ativação vale para novos processamentos. Para o acervo existente, o [plano de atualização por impacto](../adr/ADR-118.md) identifica etapas afetadas e propõe lotes para execução gradual após aprovação administrativa explícita. Para atualizações de grande impacto, o [lote piloto](../adr/ADR-119.md) compara uma amostra representativa com a versão anterior segundo as métricas e os limites do plano aprovado.

O [ADR-120](../adr/ADR-120.md) separa a geração vigente da geração em avaliação. Publicar os resultados do piloto somente após aprovação e revalidação de versões e permissões. O [ADR-121](../adr/ADR-121.md) distingue a reversão do perfil para novos processamentos da restauração do acervo com a geração anterior temporariamente retida.

**O administrador poderá**

- Criar versões.
- Testar perfis.
- Comparar qualidade.
- Ativar nova versão.
- Reprocessar documentos selecionados.
- Reindexar lotes.
- Acompanhar custos e desempenho.
- Retornar à versão anterior quando possível.

Ao [atualizar uma análise](../adr/ADR-084.md), verificar as versões e dependências de cada etapa antes de reutilizar extrações ou índices.

Alterar pesos de recuperação não necessariamente requer
reindexação.

Alterar modelo de embedding ou chunking normalmente exige
reprocessamento.

Não sobrescrever silenciosamente índices e configurações
anteriores.

## 10.5. Métricas

- Recall@K.
- Precision@K.
- MRR.
- Precisão das citações.
- Fidelidade factual.
- Latência.
- Consumo de tokens.
- Custo computacional.

O objetivo é garantir que a estratégia de busca e análise
respeite as particularidades de cada tipo de documento.

Esse requisito pertence às features 28 e 31.

Não constitui uma nova feature independente.
