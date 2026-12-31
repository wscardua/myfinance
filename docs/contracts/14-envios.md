# PB-14 — Retomada do envio de documentos

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [ARQ-03](../architecture/ARQ-03-grpc.md) prevê envio em blocos por gRPC e acesso ao S3 coordenado pelo servidor. A [ARQ-08](../architecture/ARQ-08-documents.md) atribui a Documents o cadastro, as versões e o processamento por perfil. A decisão trata do trabalho preservado quando a conexão cai antes da conclusão.

| Opção | Recuperação | Consequência |
|---|---|---|
| A · Reiniciar o arquivo | Consultar a situação e, se a transferência estiver incompleta, reiniciar o conteúdo sob a mesma intenção. | Simplifica o controle temporário, mas repete a transmissão de todos os bytes já recebidos. |
| B · Retomar do último bloco confirmado | Consultar o intervalo contínuo já armazenado e enviar somente o restante do mesmo arquivo. | Evita repetir blocos confirmados. Exige verificar a identidade do arquivo e eliminar transferências abandonadas. |

## Decisão aprovada · 30/12/2026

**Opção B.** Manter uma referência temporária por envio. O servidor informa em next_offset a quantidade de bytes consecutivos confirmados, que corresponde à posição inicial do próximo bloco. Revalidar a identidade, o workspace e o destino em cada retomada. O identificador do envio não concede acesso ao arquivo.

### Contratos aprovados

Usar chamadas unárias, exceto UploadDocument, que recebe um fluxo de blocos do cliente. Campos obrigatórios salvo indicação contrária.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| BeginUpload | 1 · workspace_id string UUID, 2 · idempotency_key string, 3 · size_bytes int64 positivo, 4 · file_digest bytes, 5 · document_id string UUID opcional | Criar ou recuperar a intenção autorizada. Vincular tamanho, identidade binária e destino. Para nova versão, exigir autorização sobre o cadastro. Retornar UploadStatus. |
| UploadDocument | Cada bloco contém 1 · upload_id string UUID, 2 · offset int64 não negativo, 3 · data bytes, 4 · block_digest bytes | Uma transferência por fluxo. Validar limite, posição e integridade antes de confirmar armazenamento. Retornar UploadStatus ao encerrar o fluxo. |
| GetUploadStatus | 1 · workspace_id e 2 · upload_id strings UUID | Consultar sem gravar conteúdo. Após desconexão, usar o progresso confirmado pelo servidor. |
| UploadStatus | 1 · upload_id string UUID, 2 · state enum, 3 · next_offset int64, 4 · expires_at Timestamp condicional, 5 · version_id string UUID opcional | Distinguir recebimento, validação, decisão sobre duplicidade, conclusão, cancelamento e expiração. Informar a versão concluída somente com acesso vigente. |
| CompleteUpload | 1 · workspace_id e 2 · upload_id strings UUID, 3 · duplicate_action enum opcional | Verificar arquivo integral antes de publicar. Permitir abrir o existente, confirmar cópia independente ou cancelar diante de duplicidade autorizada. Devolver a situação original em repetições. |

- Confirmar apenas blocos consecutivos armazenados e verificados. Repetir um bloco idêntico não avança o contador novamente. Se dois fluxos disputarem a mesma posição, confirmar apenas uma gravação e conferir o conteúdo da outra. Em lacuna ou divergência, rejeitar a escrita sem substituir conteúdo confirmado. Para arquivo local alterado, solicitar novo envio. Validar no servidor a identidade integral antes de concluir.
- Aplicar o [ADR-130](../adr/ADR-130.md) apenas a um novo envio intencional. Não revelar arquivos privados ou de outro workspace. O [reaproveitamento físico](../adr/ADR-131.md) exige compatibilidade de políticas e preserva cadastros independentes.
- Interromper o fluxo de uma [sessão encerrada](../adr/ADR-194.md). A retomada exige sessão válida do mesmo usuário e acesso atual. Ao expirar, recusar novos blocos e iniciar a limpeza. Excluir apenas temporários sem referência vigente.
- Quando a decisão resultar em nova versão ou cadastro, após a validação, vincular a versão documental e a solicitação de [processamento assíncrono](../data-model/18-filas.md) sem duplicação. Uma transferência parcial permanece fora do OCR, da busca, das memórias e da recuperação documental. Separar conclusão do envio de conclusão do processamento.

### Correspondência física aprovada

Em documents.uploads, exigir id UUID primário, workspace_id e user_id UUID, chave de intenção TEXT, tamanho e posição confirmada BIGINT, identidade binária BYTEA, estado TEXT e vencimento TIMESTAMPTZ. Referências ao cadastro de destino e à versão concluída são opcionais conforme o estado. Garantir unicidade por workspace, usuário e intenção, além de (workspace_id, id). Indexar o vencimento dos envios incompletos.

Em documents.upload_blocks, identificar cada bloco por workspace, envio e posição inicial, com referência composta ao envio. Registrar tamanho positivo, identidade binária e referência ao armazenamento temporário. Preservar os bytes fora do PostgreSQL. Coordenar a conclusão e a limpeza para não excluir um objeto confirmado. Manter conteúdo e credenciais fora de logs. Definir limites de tamanho, validade e custo de armazenamento antes da implementação.

### Verificações previstas

Interromper a transferência depois de três blocos confirmados e um quarto enviado sem resposta. Consultar o servidor e retomar do quarto ou quinto bloco conforme a confirmação real. Simular perda da resposta final e verificar que a mesma intenção recupera a versão sem criar outro cadastro ou tarefa. Repetir com acesso revogado, arquivo alterado e envio expirado.

Repetir o último bloco já confirmado antes de continuar e verificar que next_offset permanece inalterado. Tentar substituir o mesmo bloco por bytes divergentes e verificar que o original continua íntegro. Em novo envio intencional do mesmo arquivo, aplicar a escolha de duplicidade somente sobre cadastros autorizados.
