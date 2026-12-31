# PB-23 — Edição de cadastros por campo

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [PB-02](02-conflitos.md) impede sobrescrita de versões desatualizadas. A [PB-04](04-compatibilidade.md) preserva a compatibilidade entre clientes. Falta definir como o pedido de edição identifica os campos que o usuário realmente quis modificar, inclusive ao limpar um dado opcional.

| Opção | Pedido de edição | Consequência |
|---|---|---|
| A · Formulário completo | Reenviar todos os campos editáveis da versão do formulário. O servidor preserva os campos fora dessa versão. | Simplifica a montagem do pedido. Exige distinguir valores omitidos por incompatibilidade ou restrição de acesso. |
| B · Campos selecionados | Enviar os valores editados e uma lista explícita dos campos que devem mudar. | Evita retransmitir dados intocados. Exige validar a lista e distinguir remoção intencional, ausência e valores como zero. |

## Decisão aprovada · 30/12/2026

**Opção B.** Aplicar uma convenção comum aos métodos de edição de cada domínio. Manter contratos próprios para criação, mudança de titularidade, permissões, arquivamento, mesclagem e operações financeiras. Uma edição de nome nunca altera o saldo, o histórico, a moeda ou a visibilidade.

### Contratos aprovados

Cada método unário recebe uma mensagem específica com os mesmos quatro campos externos. Usar os [tipos comuns](04-compatibilidade.md). A sessão determina a identidade. O servidor verifica o vínculo, o recurso e cada campo solicitado antes de gravar.

| Campo do pedido | Tipo obrigatório | Regra |
|---|---|---|
| 1 · context | WriteContext da [PB-06](06-operacoes.md) | Identificar workspace e intenção. Revalidar a autorização antes de recuperar um resultado. |
| 2 · resource_id | string UUID | Resolver no domínio e workspace da operação. |
| 3 · precondition | EditPrecondition da [PB-02](02-conflitos.md) | Exigir a versão positiva exibida ao usuário. |
| 4 · changes | Mensagem tipada por cadastro | Exigir 1 · update_mask do tipo google.protobuf.FieldMask e os campos permitidos abaixo. |

| Método | Campos da mensagem de alterações, opcionais conforme a seleção | Verificação específica |
|---|---|---|
| UpdateAccount | 2 · name string | [Conta](../features/FEATURE-02.md) autorizada. Preservar instituição, moeda e saldo. |
| UpdateCategory | 2 · name, 3 · icon e 4 · color strings | [Categoria](../features/FEATURE-05.md) do workspace. Preservar direção e hierarquia. |
| UpdateSupplier | 2 · name e 3 · default_category_id strings | [Fornecedor](../features/FEATURE-06.md) privado. Validar a referência UUID à categoria. Permitir removê-la sem reclassificar compras passadas. |
| UpdateWallet | 2 · name string | [Carteira](../features/FEATURE-32.md) autorizada. Não alterar ativos, posições ou movimentações. |
| UpdateProject | 2 · name string | [Projeto](../features/FEATURE-15.md) com permissão de edição vigente. Impedir escrita com titularidade pendente. |
| UpdateGoal | 2 · name string | [Meta](../features/FEATURE-14.md) autorizada. Preservar reservas e vínculos com projetos. |

- Rejeitar com INVALID_ARGUMENT uma lista vazia, caminhos desconhecidos, curingas, duplicatas e valores enviados fora da lista. Campo ausente da lista permanece intacto. Dentro da lista, omitir o valor solicita remoção somente para um campo anulável. Rejeitar nome ausente ou vazio. Recusar alteração de campo restrito sem revelar seu conteúdo.
- Confirmar a combinação inteira em uma transação curta. Validar a versão mesmo quando duas pessoas mudarem campos diferentes. Em conflito, renovar a comparação e exigir a decisão explícita do usuário. Nunca combinar edições automaticamente.
- Devolver 1 · resource_id string UUID e 2 · version int64 positiva. A mesma intenção com os mesmos campos e valores recupera o recibo original. Incluir a seleção normalizada na comparação de conteúdo. Uma nova edição recebe outra chave.
- Preservar as regras de [arquivamento e cancelamento](../adr/ADR-043.md), a confirmação específica de mesclagens e a [reversão vinculada](../adr/ADR-024.md). A lista de campos não autoriza produzir uma movimentação ou aprovar proposta de IA.

### Correspondência física

Reutilizar as chaves da [MD-01](../data-model/01-chaves.md) e a versão BIGINT positiva do registro no domínio responsável. Para cada cadastro, name TEXT obrigatório e não vazio. Em financial.categories, icon e color TEXT opcionais. Em financial.suppliers, default_category_id UUID opcional com referência composta a (workspace_id, id) da categoria e índice pelas mesmas colunas. Conferir a versão e avançá-la na mesma transação da alteração. A lista de campos é transitória. Manter o recibo de intenção por usuário, workspace e método conforme a [PB-01](01-gravacoes.md), sem criar lançamento monetário para uma edição cadastral.

### Verificações previstas

1. Renomear um fornecedor em cliente que desconheça a categoria padrão. Verificar que o vínculo continua intacto. Limpar explicitamente o vínculo e preservar o histórico das despesas.
2. Tentar alterar o nome e a visibilidade de uma carteira na mesma chamada. Recusar o pedido inteiro e manter a versão anterior.
3. Alterar a cor de uma categoria em duas sessões. Recusar a segunda gravação desatualizada. Repetir a primeira intenção e conferir que a versão não avança novamente.

## Revisão de acesso · [UX-23](../ux/23-acesso.md) · 31/12/2026

Contratos independentes da edição de campos. Cada par de métodos é implementado no domínio proprietário, com identidade e elegibilidade validadas pelos contratos públicos de Identity.

| Domínio | Recurso | Prévia | Confirmação |
|---|---|---|---|
| Financial | Conta | PreviewAccountAccess | ConfirmAccountAccess |
| Financial | Carteira de criptoativos | PreviewWalletAccess | ConfirmWalletAccess |
| Planning | Projeto | PreviewProjectAccess | ConfirmProjectAccess |
| Documents | Documento | PreviewDocumentAccess | ConfirmDocumentAccess |

- Prévia recebe 1 · workspace_id e 2 · resource_id strings UUID, 3 · expected_version int64 positiva, 4 · visibility enum e 5 · membership_ids repeated string UUID. Usar vínculos distintos do mesmo espaço, apenas para consulta restrita. Preservar titular e validar o [escopo da delegação](../adr/ADR-176.md). Mudanças de delegação exigem ação própria do titular.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · visibility enum e 4 · changes repeated AccessChange. Cada item identifica 1 · membership_id string UUID, 2 · label string autorizado e 3 · effect enum GAIN, KEEP ou LOSE. Mostrar GAIN e KEEP na lista final. Para compartilhamento geral, avisar que membros elegíveis futuros também poderão consultar. Documentos vinculados mantêm permissões independentes.
- Confirmação recebe 1 · workspace_id e 2 · preview_id strings UUID e 3 · intent_key string. Revalidar sessão, vínculo, domínio, recurso, autoridade, prazo, versões e público efetivo antes da gravação. Em divergência, interromper e renovar a comparação apenas se autorizado. Retornar a versão de acesso confirmada. Recuperar repetições pela [PB-01](01-gravacoes.md) e aplicar a [MD-02](../data-model/02-acesso.md).
- Verificar os quatro tipos com inclusão de Ana e remoção de Bruno. Recusar alteração do próprio acesso pelo delegado e prévia desatualizada após mudança de papel. Conferir que um novo vínculo não recupera seleções antigas. Bloquear imediatamente resultados derivados sem autorização, inclusive buscas, memórias e tarefas em andamento.

### Carteiras, ativos e referências de preço · [UX-37](../ux/37-cadastro-cripto.md) aprovada em 31/12/2026

Chamadas de Financial para o desktop. Derivar usuário da sessão. Campos obrigatórios salvo indicação contrária. O fluxo reúne ações distintas e informa o que já foi salvo. Permitir concluir sem mapear uma fonte. Reutilizar [WriteContext](06-operacoes.md) e a [PB-01](01-gravacoes.md) com uma intenção por ação.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| CreateCryptoWallet | 1 · context WriteContext, 2 · name string, 3 · kind enum, 4 · institution_id string UUID opcional | Validar nome, tipo do [ADR-050](../adr/ADR-050.md) e instituição autorizada. Privada por padrão. Retornar 1 · wallet_id string UUID e 2 · version int64 positiva. |
| RegisterCryptoAsset | 1 · context WriteContext, 2 · network string, 3 · asset_key string, 4 · symbol string, 5 · scale_policy_version int64 positiva | Conferir rede e identificador canônico nativo ou do token e escala no servidor. Retornar 1 · asset_id string UUID e 2 · version int64 positiva. Em concorrência, impedir duplicata e solicitar revisão de divergências. |
| FindCryptoQuoteSources | 1 · workspace_id e 2 · asset_id strings UUID, 3 · search string opcional | Consultar somente catálogo autorizado já disponível. Retornar lista de QuoteSourceCandidate, inclusive vazia. A pesquisa manual usa as mesmas validações. |
| QuoteSourceCandidate | 1 · source_id string UUID, 2 · public_id string, 3 · network string, 4 · asset_key string, 5 · unit string, 6 · catalog_version int64 positiva, 7 · mapping_version int64 positiva opcional | Mostrar identificadores local e público lado a lado. Distinguir vínculo existente de sugestão. Não enviar dados privados ao provedor. |
| ConfirmCryptoQuoteMapping | 1 · context WriteContext, 2 · asset_id string UUID, 3 · asset_version int64 positiva, 4 · candidate QuoteSourceCandidate | Exigir decisão explícita do usuário com autorização para alterar o mapeamento do espaço. Retornar 1 · mapping_id string UUID e 2 · version int64 positiva. |

- Registrar carteira e ativo conforme a [MD-07](../data-model/07-criptoativos.md). As redes de saque e a coincidência de símbolo não comprovam identidade. Manter dados ambíguos em revisão sem consolidar quantidades. Não solicitar dados de custódia. O registro de quantidade segue a [PB-38](38-abertura-cripto.md).
- Antes de confirmar, avisar que o vínculo vale para o ativo no espaço, sem expor outras carteiras. A capacidade de editar uma carteira não concede permissão para alterar o catálogo. Revalidar a fonte habilitada, identidade, rede, unidade, versão do catálogo e vínculo vigente. Não confiar na sugestão devolvida pelo cliente. Versão de vínculo ausente pressupõe ausência de vínculo. Se houver alteração, renovar a revisão. Reutilizar um vínculo idêntico autorizado.
- Gravar vigência, intenção, auditoria e evento atomicamente conforme a [MD-08](../data-model/08-cotacoes.md). Uma falha não altera o vínculo anterior. Não disparar coleta extra. Preservar preços manuais elegíveis e avaliações anteriores da [PB-10](10-carteira.md). Sem preço, manter a quantidade confirmada e sinalizar cobertura incompleta.
- Verificar símbolos iguais em redes distintas, contratos distintos na mesma rede, fonte desabilitada após consulta, tentativa sem permissão e cadastro sem fonte. Repetir a confirmação em duas carteiras do mesmo espaço e conferir a existência de um único vínculo vigente compatível.
