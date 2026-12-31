# PB-15 — Busca, trechos e abertura de documentos

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [FEATURE 28](../features/FEATURE-28.md) e a [ARQ-08](../architecture/ARQ-08-documents.md) combinam busca textual, semântica e por metadados segundo o [perfil de cada tipo](../adr/ADR-134.md). A decisão trata de quando transmitir ao cliente o texto encontrado em uma pesquisa manual. A recuperação de fontes para IA continua sujeita às próprias permissões.

| Opção | Resultado da pesquisa | Consequência |
|---|---|---|
| A · Trecho na lista | Enviar uma prévia curta de cada resultado quando autorizada e permitida pelo modo de privacidade. | Facilita comparar resultados rapidamente. Envia texto privado de itens que talvez não sejam abertos. |
| B · Trecho sob demanda | Exibir os dados mínimos permitidos e buscar o trecho quando o usuário selecionar a opção de prévia. | Limita a exposição de conteúdo e permite conferir o acesso novamente. Cada prévia exige outra consulta. |

## Decisão aprovada · 30/12/2026

**Opção B.** Carregar o trecho somente quando o usuário solicitar a prévia na busca manual. Separar a lista, a leitura do trecho e a abertura do original. A lista pode indicar tipo, versão e página quando disponíveis. Aplicar a ocultação da interface também a nomes, miniaturas, trechos e anúncios acessíveis. Não pré-carregar texto em segundo plano.

### Contratos aprovados

Chamadas de Documents conforme a [ARQ-03](../architecture/ARQ-03-grpc.md). Campos obrigatórios salvo indicação contrária. Derivar a identidade da sessão e conferir o workspace, o cadastro e a versão no servidor.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| SearchDocuments | 1 · workspace_id string UUID, 2 · query string, 3 · type_ids repeated string UUID, 4 · page PageRequest opcional, 5 · version_id string UUID opcional | Retornar 1 · hits repeated DocumentHit e 2 · page PageInfo. Aplicar a [PB-03](03-paginacao.md) apenas aos resultados autorizados. |
| DocumentHit | 1 · document_id e 2 · version_id strings UUID, 3 · type_id string UUID opcional, 4 · page_number int32 positivo opcional, 5 · excerpt_ref string opcional, 6 · provisional bool | Referência opaca quando houver trecho. Omitir conteúdo extraído e referências físicas de armazenamento. |
| GetDocumentExcerpt | 1 · workspace_id, 2 · document_id e 3 · version_id strings UUID, 4 · excerpt_ref string | Devolver 1 · text string e 2 · pages repeated int32. Limitar o texto ao trecho autorizado e identificar as páginas conhecidas. |
| GetFieldEvidence | 1 · workspace_id, 2 · document_version_id, 3 · extraction_id, 4 · field_id e 5 · evidence_id strings UUID, 6 · revision int64 positiva | Para a [UX-16](../ux/16-comprovantes.md), devolver 1 · page_number int32 positivo quando conhecido, 2 · crop_png bytes opcional e 3 · unavailable_reason código se o recorte autorizado não puder ser gerado. |
| DownloadDocument | 1 · workspace_id, 2 · document_id e 3 · version_id strings UUID | Fluxo do servidor para a versão solicitada. Cada bloco traz 1 · offset int64 não negativo, 2 · data bytes e 3 · version_id string UUID. Revalidar o acesso antes de cada bloco e interromper em caso de revogação. |

- Respeitar a [versão de referência](../adr/ADR-133.md), a seleção histórica e as ambiguidades. Para tipo pendente, limitar a consulta à [busca textual provisória](../adr/ADR-114.md) e identificar a limitação. Excluir pilotos e gerações inválidas.
- Vincular a referência ao usuário, workspace, cadastro, versão, geração e trecho. Conferir o acesso atual antes de buscar conteúdo. Uma referência vencida ou vinculada a outro usuário não permite recuperar o texto. Se a geração tiver sido substituída, devolver FAILED_PRECONDITION com SEARCH_RESULT_EXPIRED e orientar nova consulta. Não substituir a fonte silenciosamente.
- Com privacidade ativa, manter o texto oculto e exigir a [confirmação por abertura](../adr/ADR-271.md) do original. A seleção de um resultado não confirma a abertura nem concede permissão de exportação. O servidor coordena o acesso ao S3 e [revalida a sessão](../adr/ADR-194.md) antes de cada envio.
- Não registrar a pesquisa, o conteúdo ou credenciais nos logs. Em perda de acesso, retirar os resultados afetados, inclusive totais, interromper o fluxo e descartar respostas tardias.

Na [PB-34](34-revisao-documental.md), obter os identificadores em ListFieldReviews. Em GetFieldEvidence, validar sessão, autorização das fontes e derivados, versão, extração, revisão, perfil e vínculo da evidência ao campo. Documents delimita a região pela evidência original. Não aceitar coordenadas livres do cliente. Entregar apenas o recorte necessário e legível. Se não houver região confiável ou o recorte expuser outros campos protegidos, informar a limitação sem enviar a página inteira. Recusar acesso revogado sem revelar metadados. Não registrar o conteúdo nos logs.

### Correspondência física aprovada

Reutilizar as versões, perfis e fontes da [MD-13](../data-model/13-metadados.md) e os vínculos da [MD-14](../data-model/14-geracoes.md). Manter referências de consulta temporárias sem copiar trechos ou vetores. A identidade física compartilhada de um original não concede acesso a outro cadastro conforme o [ADR-131](../adr/ADR-131.md).

### Verificações previstas

Pesquisar um contrato com dois resultados autorizados e outro privado. Conferir que a lista e os totais excluem o privado e que o texto só chega após solicitar a prévia. Revogar o acesso entre a busca e a leitura do trecho e verificar a recusa. Trocar a geração entre as duas chamadas e conferir o pedido de nova pesquisa. Cancelar a abertura do original com privacidade ativa e verificar que nenhum bloco é transferido.

Revogar o acesso durante a transferência e conferir a interrupção antes do próximo bloco. Em nova abertura com privacidade ativa, exigir outra confirmação mesmo que a versão continue igual.
