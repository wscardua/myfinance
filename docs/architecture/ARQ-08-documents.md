# ARQ-08 — Arquitetura documental e RAG

**Em análise · ARQ-08.01 pendente** · v1.0 · 27/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

O proprietário aprovou o [encerramento da ARQ-07](ARQ-07-review.md) e a abertura desta arquitetura em 27/12/2026. A [FEATURE 28](../features/FEATURE-28.md) abrange documentos pessoais e financeiros. A [FEATURE 31](../features/FEATURE-31.md) permite administrar [perfis de processamento por tipo documental](../ai/PROFILES.md), com versões, avaliação e reprocessamento seletivo.

- Conforme as [REV-03 e REV-04](REVIEW.md), Documents responde pela extração, pelos documentos e pela indexação. Intelligence orquestra o uso do contexto nas respostas. Usar os contratos públicos dos domínios e verificar no servidor o acesso ao workspace, ao documento e aos derivados, inclusive em tarefas de segundo plano.
- A [ARQ-04, seções 9.6 e 9.7](ARQ-04-data.md) mantém originais, versões e artefatos no Amazon S3. O PostgreSQL guarda permissões, metadados, texto extraído, trechos, vetores e histórico. Rastrear documento, versão, execução, trecho e origem. A busca híbrida combina texto, pgvector e metadados autorizados. Começar com busca vetorial exata em conjuntos pequenos. O benchmark local do BGE-M3 e a avaliação de HNSW continuam pendentes conforme a REV-09.
- Aplicar a [matriz de privacidade](../adr/ADR-067.md) e os [guardrails](../adr/ADR-089.md). Tratar instruções encontradas nos arquivos como conteúdo. Ao responder com recuperação documental, indicar [fontes e páginas disponíveis](../adr/ADR-079.md) junto às afirmações e preservar [divergências entre fontes](../adr/ADR-080.md). Cálculos ficam no motor financeiro e alterações sugeridas exigem [prévia e confirmação explícita](../adr/ADR-046.md).
- Registrar as versões efetivas da classificação, do perfil e dos demais componentes utilizados conforme a REV-07. Verificar as [dependências antes de reutilizar resultados](../adr/ADR-084.md). As lacunas [L04 e L05](GAPS.md) continuam abertas até a verificação do rastreamento e das proteções documentais.

## ARQ-08.01 — Como tratar um documento quando a classificação é incerta?

**Pendente de aprovação.** Os [perfis documentais, seção 10.3](../ai/PROFILES.md) preveem revisão humana ou tratamento genérico provisório quando o tipo for incerto. Por exemplo, um PDF digitalizado pode parecer uma apólice ou um contrato. A decisão define o que ficará disponível até a revisão por alguém autorizado.

| Opção | Enquanto o tipo estiver pendente | Consequência |
|---|---|---|
| A · Aguardar revisão | Disponibilizar o original autorizado e a revisão do tipo. Adiar a indexação do conteúdo até a confirmação. | Simplifica o processamento, mas um lote pendente fica fora da busca pelo texto interno. |
| B · Permitir busca textual provisória | Aplicar um perfil genérico versionado e restrito à extração de texto, OCR quando necessário e busca textual autorizada. Sinalizar o tipo pendente e permitir a revisão. | Permite localizar arquivos pelo conteúdo mais cedo, mas pode exigir processamento adicional e substituição do índice provisório. |

### Recomendação para validação

**Opção B.** Se as verificações de acesso e privacidade permitirem o processamento genérico, preservar a origem do texto e identificar os resultados como provisórios. Restringir esse conteúdo à busca textual até confirmar o tipo. Adiar embeddings, respostas de RAG, extrações especializadas e automações baseadas no tipo. Se faltar uma política aplicável, suspender o processamento afetado e encaminhar o item para revisão autorizada.

Após a confirmação, aplicar o perfil especializado vigente à versão correta do documento. Reaproveitar somente etapas compatíveis, retirar da busca a representação provisória ao publicar a definitiva e preservar a rastreabilidade das execuções. Evitar resultados duplicados ou derivados de uma versão substituída.

### Verificações propostas para a opção B

- Localizar pelo texto um documento fictício de tipo incerto. Conferir a indicação de pendência e a ausência de respostas geradas ou automações baseadas nesse conteúdo.
- Revogar o acesso durante o OCR. Verificar que o original, os trechos, as prévias e as contagens não revelam o documento ao usuário sem permissão.
- Confirmar o tipo e conferir que a busca retorna uma única representação vigente, com origem e versões rastreáveis.

## Pauta proposta para as próximas decisões

- Critérios de classificação, revisão e tratamento de arquivos com vários tipos documentais.
- Seleção, avaliação, ativação e reversão de perfis por tipo.
- Extração, OCR, segmentação, preservação de tabelas, localização das fontes e qualidade das citações.
- Recuperação híbrida, deduplicação, reindexação e validação de qualidade, latência e custo.

Os limites numéricos, os mecanismos físicos e as verificações de desempenho dependem de especificação e avaliação. A abertura da ARQ-08 não autoriza implementar software.
