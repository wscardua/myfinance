# MD-01 — Chaves e integridade por workspace

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [ARQ-04](../architecture/ARQ-04-data.md) prevê UUIDs e exige workspace_id nas tabelas do espaço. O [ADR-004](../adr/ADR-004.md) combina autorização no servidor, integridade referencial e RLS na transação. A decisão abaixo trata das entidades com identidade própria vinculadas a um workspace. Dados globais, pessoais e operacionais seguem seu escopo real. Tabelas de associação podem ter chave própria formada pelas colunas do vínculo.

## Decisão estrutural

Uma versão de documento do espaço A não pode apontar para um documento do espaço B, mesmo quando o usuário pertence aos dois espaços. Nas duas opções, a chave estrangeira inclui o workspace e o identificador do recurso.

| Opção | Chave da entidade | Consequência |
|---|---|---|
| A · Chave primária composta | PRIMARY KEY (workspace_id, id) | Evita um segundo índice único para o par. A identidade depende do par e o banco permite repetir o mesmo id em espaços distintos. |
| B · UUID individual e vínculo composto | PRIMARY KEY (id) e UNIQUE (workspace_id, id) nas tabelas referenciadas por esse par | Garante unicidade do UUID na tabela e mantém o vínculo no espaço correto. O índice adicional consome armazenamento e aumenta o trabalho de escrita. |

## Decisão aprovada · 30/12/2026

**Opção B.** Usar UUID como chave primária individual estável. Incluir workspace_id nas chaves estrangeiras entre entidades do mesmo espaço e garantir UNIQUE (workspace_id, id) no destino dessas referências. Usar referências obrigatórias não nulas. Não criar o índice único adicional em tabelas sem referência que o exija. O UUID isolado nunca concede acesso.

### Exemplo físico parcial proposto

| Tabela | Colunas obrigatórias | Restrições e consulta |
|---|---|---|
| documents.documents | id UUID, workspace_id UUID | Chave primária em id e unicidade de (workspace_id, id). |
| documents.document_versions | id UUID, workspace_id UUID, document_id UUID | Chave primária em id. Chave estrangeira (workspace_id, document_id) referencia documents.documents (workspace_id, id). Índice (workspace_id, document_id) para listar versões de um documento. |

O exemplo cobre apenas o vínculo entre versão e documento. A seleção da [versão de referência](../adr/ADR-133.md) exige ainda garantir que a versão pertença ao documento escolhido. Preservar os perfis por tipo e a autorização do [recurso](../adr/ADR-174.md) independentemente da conta vinculada.

## Casos de verificação para a implementação

- Aceitar a versão do documento A no mesmo workspace quando o acesso estiver autorizado. Rejeitar na inserção e na atualização qualquer par que aponte para documento de outro espaço.
- Com a opção B, rejeitar o mesmo id em duas linhas da mesma tabela, mesmo em workspaces distintos.
- Negar leitura e escrita sem contexto transacional válido. Verificar a reutilização de conexões e os workers, inclusive após revogação de acesso.
- Negar acesso a um documento privado do mesmo workspace sem autorização. Aplicar a [REV-04](../architecture/REVIEW.md) às versões, trechos, buscas e resultados derivados.
