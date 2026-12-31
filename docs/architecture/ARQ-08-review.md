# ARQ-08 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 30 decisões** · v1.1 · 27/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [arquitetura documental e RAG](ARQ-08-documents.md) cobre a [gestão documental](../features/FEATURE-28.md) e a [administração dos perfis](../features/FEATURE-31.md). Documents responde pelos arquivos, pela extração e pelos índices. Intelligence coordena a recuperação e a resposta usando os contratos públicos. O servidor revalida o acesso ao workspace e aos recursos em cada etapa, inclusive nos workers. Os cálculos permanecem no motor financeiro e mudanças financeiras propostas exigem confirmação.

## Decisões por questão

| Questão | Decisão aprovada |
|---|---|
| ARQ-08.01 | [ADR-114 — Busca textual provisória para documentos de tipo incerto](../adr/ADR-114.md) |
| ARQ-08.02 | [ADR-115 — Classificação documental por confiança e evidências](../adr/ADR-115.md) |
| ARQ-08.03 | [ADR-116 — Divisão sugerida de PDFs com revisão humana](../adr/ADR-116.md) |
| ARQ-08.04 | [ADR-117 — Reprocessamento seletivo após correção do tipo documental](../adr/ADR-117.md) |
| ARQ-08.05 | [ADR-118 — Plano de atualização do acervo por impacto](../adr/ADR-118.md) |
| ARQ-08.06 | [ADR-119 — Lote piloto para atualizações documentais de grande impacto](../adr/ADR-119.md) |
| ARQ-08.07 | [ADR-120 — Isolamento dos resultados do piloto documental](../adr/ADR-120.md) |
| ARQ-08.08 | [ADR-121 — Reversão documental com retenção temporária da geração anterior](../adr/ADR-121.md) |
| ARQ-08.09 | [ADR-122 — OCR seletivo por página em PDFs mistos](../adr/ADR-122.md) |
| ARQ-08.10 | [ADR-123 — Revisão por campo após leitura incerta no OCR](../adr/ADR-123.md) |
| ARQ-08.11 | [ADR-124 — Preservação de correções humanas no reprocessamento documental](../adr/ADR-124.md) |
| ARQ-08.12 | [ADR-125 — Reconstrução de tabelas por continuidade entre páginas](../adr/ADR-125.md) |
| ARQ-08.13 | [ADR-126 — Blocos de linhas com acesso individual em tabelas extensas](../adr/ADR-126.md) |
| ARQ-08.14 | [ADR-127 — Referências explícitas entre cláusulas da mesma versão](../adr/ADR-127.md) |
| ARQ-08.15 | [ADR-128 — Vínculos sugeridos entre contratos e aditivos com confirmação humana](../adr/ADR-128.md) |
| ARQ-08.16 | [ADR-129 — Histórico de alterações contratuais por cláusula e assunto](../adr/ADR-129.md) |
| ARQ-08.17 | [ADR-130 — Escolha do usuário ao reenviar um arquivo idêntico](../adr/ADR-130.md) |
| ARQ-08.18 | [ADR-131 — Reutilização física de originais idênticos no mesmo workspace](../adr/ADR-131.md) |
| ARQ-08.19 | [ADR-132 — Sugestão de nova versão documental com confirmação humana](../adr/ADR-132.md) |
| ARQ-08.20 | [ADR-133 — Escolha explícita da versão de referência para busca e RAG](../adr/ADR-133.md) |
| ARQ-08.21 | [ADR-134 — Prioridades da busca híbrida por perfil e consulta](../adr/ADR-134.md) |
| ARQ-08.22 | [ADR-135 — Consolidação de trechos sobrepostos no contexto da IA](../adr/ADR-135.md) |
| ARQ-08.23 | [ADR-136 — Recuperação seletiva de trechos vizinhos por perfil](../adr/ADR-136.md) |
| ARQ-08.24 | [ADR-137 — Cobertura por fonte e critério em comparações documentais](../adr/ADR-137.md) |
| ARQ-08.25 | [ADR-138 — Busca complementar direcionada a lacunas em comparações](../adr/ADR-138.md) |
| ARQ-08.26 | [ADR-139 — Pares de cenários com trechos semelhantes por perfil documental](../adr/ADR-139.md) |
| ARQ-08.27 | [ADR-140 — Resultados individuais e taxa de acerto por par de cenários](../adr/ADR-140.md) |
| ARQ-08.28 | [ADR-141 — Comparação de configurações nos pares conclusivos comuns](../adr/ADR-141.md) |
| ARQ-08.29 | [ADR-142 — Avaliação de resumos com e sem instruções indevidas](../adr/ADR-142.md) |
| ARQ-08.30 | [ADR-143 — Verificação das versões na recuperação documental com mudança e reversão](../adr/ADR-143.md) |

## Riscos e verificações propostas

| Área | Risco | Verificação futura |
|---|---|---|
| Classificação e processamento | Um tipo incorreto pode gerar uma extração inadequada. | Exercitar o perfil provisório, a revisão humana, a divisão de PDFs e o reprocessamento seletivo. |
| Atualização do acervo | Um piloto pode expor resultados ainda em avaliação. | Verificar isolamento, aprovação, publicação e restauração com permissões atuais. |
| OCR e tabelas | Um valor incerto ou uma linha repetida pode alterar a leitura de um extrato. | Conferir correções humanas, continuidade entre páginas, limites de conta e moeda e referências de cada linha. |
| Contratos e versões | Uma minuta pode ser confundida com uma obrigação vigente. | Distinguir duplicatas, revisões e aditivos. Consultar períodos diferentes preservando a referência escolhida e as datas de efeito. |
| Busca e comparações | A resposta pode omitir uma exceção ou interpretar ausência de evidência como isenção. | Verificar cobertura por fonte e critério, recuperação de vizinhos, citações e limites das buscas complementares. |
| Avaliação | Taxas altas podem esconder casos inconclusivos. | Conferir resultados por cenário, par e subconjunto comum, preservando bloqueios críticos e conjuntos reservados. |
| Segurança e auditoria | Uma instrução no arquivo pode afetar a resposta ou a auditoria pode atribuir versões incorretas ao histórico. | Avaliar os pares sintéticos do ADR-142 e a sequência de mudança e reversão do ADR-143. |

## Limites e próximos passos

As [lacunas L04 e L05](GAPS.md) permanecem abertas. As verificações acima ainda não foram executadas. A especificação detalhará os limites por [perfil documental](../ai/PROFILES.md), os critérios quantitativos, a retenção de gerações e os mecanismos de reindexação. Seguem pendentes as medições de qualidade, concorrência, latência e custo da [REV-09](REVIEW.md), incluindo a avaliação do BGE-M3. A escolha de índices aproximados depende de medições conforme a [ARQ-04](ARQ-04-data.md).

**Aprovação** — Em 27/12/2026, o proprietário aprovou o encerramento conceitual da ARQ-08 e autorizou a abertura da [ARQ-09](ARQ-09-events.md), dedicada a eventos e processamento assíncrono. A ARQ-10 aprofundará permissões, retenção e exclusão técnica. A implementação aguarda a conclusão da arquitetura e da especificação.
