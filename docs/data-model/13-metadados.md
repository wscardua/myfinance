# MD-13 — Metadados por tipo de documento

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-08](../architecture/ARQ-08-documents.md) mantém os originais no S3 e os registros de versões, permissões, processamento e busca no PostgreSQL. Documents aplica [perfis administrativos por tipo documental](../ai/PROFILES.md). A decisão abaixo trata de como armazenar campos que variam entre contratos, comprovantes, extratos e outros tipos.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Tabelas específicas | Usar colunas próprias para os campos de cada tipo documental. | Facilita impor restrições específicas no banco, mas novos campos estruturais podem exigir migrações e alterações nas consultas. |
| B · Modelo híbrido | Manter dados comuns e vínculos em tabelas relacionais. Validar os campos variáveis em JSONB pelo esquema versionado do perfil. | Permite adaptar os campos sem alterar tabelas a cada revisão do perfil. Exige validação explícita e índices seletivos para as buscas. |

## Decisão aprovada · 30/12/2026

**Opção B.** Manter em colunas os dados de controle, identidade, acesso, versão e origem. Reservar JSONB aos metadados variáveis conforme a [ARQ-04](../architecture/ARQ-04-data.md). Validar cada extração no servidor contra a versão do esquema vinculada à execução. A configuração do perfil controla nomes, tipos, obrigatoriedade, unidades e validações. Um novo esquema não modifica leituras anteriores.

### Recorte físico aprovado

No schema documents, usar id UUID e as [chaves compostas](01-chaves.md) para dados de workspace. Distinguir o catálogo administrativo dos registros privados.

| Tabelas | Dados e integridade |
|---|---|
| document_types, processing_profiles, processing_profile_versions, metadata_schemas | Relacionar o tipo e a versão do perfil à definição dos campos. Preservar todas as versões usadas. O catálogo não contém valores extraídos dos usuários. |
| documents, document_versions | Manter workspace_id, titularidade, visibilidade e versões lógicas. A [versão de referência](../adr/ADR-133.md) deve pertencer ao próprio cadastro. A [reutilização do original](../adr/ADR-131.md) não compartilha permissões nem metadados. |
| processing_runs | Registrar versão documental, versão de perfil, esquema efetivo, situação e instantes da execução. Indexar por workspace, versão documental e execução. |
| metadata_extractions | Vincular o resultado JSONB validado à execução de origem. Preservar a leitura automática. Manter página, trecho, método e confiança disponível por campo em registros de evidência. |
| field_reviews | Registrar a versão documental, execução de origem, caminho do campo, decisão, valor corrigido quando aplicável, autor e instante. Indexar por workspace, versão, campo e instante de revisão. |

- Para um contrato, o perfil pode definir partes e renovação. Para um comprovante, fornecedor, data e valor. Aplicar [precisão decimal](06-precisao.md) aos valores monetários. Não armazenar autorizações ou lançamentos efetivos no JSONB.
- Tratar campos incertos conforme o [ADR-123](../adr/ADR-123.md). Preservar a [correção humana](../adr/ADR-124.md) quando a origem e o significado continuarem comprovados. Suspender apenas os dados dependentes quando a correspondência for incerta.
- Revalidar acesso ao workspace, documento, versão e derivados antes da leitura, revisão, indexação e recuperação pela IA. Restringir resultados à geração válida e autorizada. Avaliar índices para filtros frequentes por perfil, sem indexar indiscriminadamente todos os campos.
- A revisão de um campo não confirma lembrete nem lançamento. Preservar as [confirmações específicas](../features/PENDING.md) e o [controle financeiro no servidor](../adr/ADR-046.md).

Para a [UX-16](../ux/16-comprovantes.md), identificar cada evidência por UUID e vinculá-la ao workspace, versão documental, extração e campo. Para recortes confiáveis, preservar página original positiva, orientação e limites normalizados em NUMERIC entre zero e um, com largura e altura positivas e região contida na página. Gerar o recorte sob demanda sem duplicar o original.

A [PB-34](../contracts/34-revisao-documental.md) exige review_id UUID por grupo e revision BIGINT positiva por campo em field_reviews. Garantir unicidade por workspace, versão documental, extração, campo e revisão. Impedir que um campo se repita no grupo. Registrar apenas decisões explícitas na mesma transação.

### Verificações previstas

O OCR lê R$ 180 e o usuário corrige para R$ 130. Uma nova execução no mesmo comprovante volta a extrair R$ 180. Com origem e significado comprovados, manter R$ 130 como valor vigente, preservar as duas leituras e sinalizar a divergência. Se o arquivo for substituído, exigir nova revisão antes de reaproveitar a correção. Nenhum desses passos gera movimentação financeira.

Se mudar o significado do campo ou houver dúvida sobre a página e o trecho correspondentes, suspender o uso do valor e dos resultados dependentes até nova revisão. Se a autorização for revogada durante o reprocessamento, impedir a publicação de resultados sem acesso vigente. Uma tarefa atrasada não pode sobrescrever uma revisão humana posterior.
