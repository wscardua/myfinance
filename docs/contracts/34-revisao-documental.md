# PB-34 — Revisão conjunta de campos documentais

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-123](../adr/ADR-123.md) permite confirmar, corrigir ou adiar cada campo incerto após OCR. O [ADR-124](../adr/ADR-124.md) protege as correções humanas no reprocessamento. A decisão trata de como salvar várias escolhas explícitas sobre a mesma versão documental.

| Opção | Gravação | Consequência |
|---|---|---|
| A · Individual | Salvar uma decisão de cada vez. | Isola conflitos. Uma revisão longa pode exigir várias confirmações e revalidações. |
| B · Seleção revisada | Salvar em uma transação as decisões individuais selecionadas pelo usuário. | Permite uma única confirmação. Se um campo selecionado mudar, o conjunto precisa de nova revisão. |

## Decisão aprovada · 30/12/2026

**Opção B.** Em um comprovante, permitir corrigir o valor, confirmar a data e deixar o fornecedor pendente. Mostrar “Salvar 2 campos revisados”. Permitir salvar um só campo. Exigir uma escolha explícita para cada campo incluído, sem aprovação geral das leituras automáticas.

### Contrato aprovado

Chamadas unárias de Documents para o desktop autenticado. Aplicar os [tipos comuns](04-compatibilidade.md) e o [perfil por tipo documental](../ai/PROFILES.md). Campos obrigatórios salvo indicação contrária.

- ListFieldReviews recebe 1 · workspace_id e 2 · document_version_id strings UUID e 3 · cursor string opcional conforme a [PB-03](03-paginacao.md). Retornar 1 · extraction_id string UUID, 2 · fields lista de campos e 3 · next_cursor string opcional. Cada campo contém 1 · field_id string UUID, 2 · revision int64 positiva, 3 · path string, 4 · reading valor tipado opcional, 5 · evidence_id string UUID e 6 · confidence decimal opcional. Revalidar o acesso ao [trecho original](15-consulta-documental.md).
- SaveFieldReviews recebe 1 · context [WriteContext](06-operacoes.md), 2 · document_version_id e 3 · extraction_id strings UUID e 4 · decisions lista não vazia de decisões. Cada decisão contém 1 · field_id string UUID, 2 · revision int64 positiva, 3 · action enum CONFIRM ou CORRECT e 4 · corrected_value tipado somente para correção. Validar o tipo, unidade e precisão pelo esquema da extração. Recusar duplicatas, campos de outra versão ou confirmação de leitura ausente. Campos adiados permanecem fora da lista.
- Revalidar acesso ao espaço, documento e derivados. Conferir a versão de origem, a extração e cada revisão selecionada na gravação. Em conflito, recusar o conjunto inteiro e aplicar a [PB-02](02-conflitos.md). Após revogação, ocultar o conteúdo protegido. Recuperar o recibo após desconexão pela [PB-01](01-gravacoes.md).
- Retornar 1 · review_id string UUID e 2 · saved_count uint32. Revalidar resultados dependentes antes de liberá-los. A gravação documental não altera lançamentos, confirma rateios ou agenda lembretes. Essas ações conservam as confirmações próprias.

### Trecho do campo ativo · [UX-16](../ux/16-comprovantes.md)

Usar [GetFieldEvidence](15-consulta-documental.md) para o recorte visual do campo ativo. GetDocumentExcerpt continua destinado ao texto. Com privacidade ativa, não antecipar a consulta. Revelar somente o campo escolhido e sua evidência. Ao trocar de campo, versão ou espaço, descartar a imagem e ignorar retornos antigos. Se o acesso for revogado, ocultar também os dados derivados. Se a extração mudar, renovar a revisão antes de salvar. Quando o recorte estiver indisponível, oferecer consulta autorizada ao original ou adiamento.

### Persistência e verificações previstas

Reutilizar field_reviews da [MD-13](../data-model/13-metadados.md). Associar cada decisão ao grupo por review_id UUID e à evidência original. Exigir revision BIGINT positiva. Garantir unicidade de (workspace_id, document_version_id, extraction_id, field_id, revision) e impedir duplicação do campo no mesmo grupo. Preservar histórico, leitura automática e autoria. Excluir conteúdo privado dos registros administrativos.

Salvar duas decisões e conferir a terceira pendente. Alterar apenas um campo selecionado em outra sessão e conferir que a tentativa desatualizada não grava nenhum deles. Após reprocessamento compatível, preservar a correção humana conforme o [ADR-124](../adr/ADR-124.md). Reprocessar a origem entre consulta e gravação e verificar a rejeição integral. Repetir uma confirmação após perda da resposta sem duplicar decisões. Revogar o acesso antes de abrir a evidência e antes de executar o reprocessamento.

Conferir correção de R$ 128 para R$ 123 sem alterar a leitura original ou o lançamento. Verificar retorno tardio após troca de campo, recorte incerto, ocultação no leitor de tela e confirmação separada de abertura do original com privacidade ativa.

### Divergência de prazo · [UX-39](../ux/39-lembretes-documentais.md) aprovada em 31/12/2026

Documents distingue o evento confirmado da versão usada em pesquisa. Verificar identidade do evento, relação com o documento ou aditivo, vigência e evidência conforme o perfil. A simples inclusão de versão, alteração da referência de busca ou coincidência de datas não caracteriza conflito. Uma leitura incerta segue a conferência de OCR. Não usá-la como data confirmada.

- GetReminderEvidence recebe 1 · workspace_id, 2 · document_id e 3 · event_id strings UUID e 4 · expected_revision int64 positiva opcional. Revalidar o destinatário e o acesso a cada versão e trecho, inclusive sob identidade restrita do worker.
- Retornar 1 · revision int64 positiva, 2 · status enum e 3 · sources lista de referências autorizadas. Cada referência contém 1 · document_version_id e 2 · field_id strings UUID, 3 · field_revision int64 positiva e 4 · event_date CivilDate opcional. Distinguir fonte válida, leitura incerta e divergência comprovada do mesmo evento. A revisão muda somente quando mudar a base relevante. Versão superada exige nova conferência.
- Recuperar trechos apenas a pedido pelos métodos da [PB-15](15-consulta-documental.md). Se o acesso falhar, não expor nem a existência da fonte. Uma falha temporária de validação adia o envio sem inventar divergência.
- Informar a [PB-37](37-alertas.md) por referência ao evento e à revisão, sem transportar o texto privado. SaveFieldReviews não agenda nem reativa uma entrega.
