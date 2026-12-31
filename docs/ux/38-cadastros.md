# UX-38 — Criação de cadastros durante o preenchimento

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre gravação e cancelamento

Ao abrir uma [conta](../features/FEATURE-02.md) ou registrar um [lançamento](../features/FEATURE-03.md), o usuário pode precisar criar uma instituição privada, uma [categoria](../features/FEATURE-05.md) ou um [fornecedor](../features/FEATURE-06.md). O que acontece com o novo cadastro se o formulário principal for cancelado?

| Opção | Quando salvar o cadastro | Consequência |
|---|---|---|
| A · Junto com o formulário | Manter o novo cadastro em rascunho até confirmar a conta ou o lançamento. | Cancelar descarta tudo. Outros formulários não podem reutilizar o cadastro antes da confirmação. |
| B · Confirmação separada | Oferecer “Criar e selecionar” no próprio formulário, com confirmação explícita e gravação independente. | O cadastro pode ser reutilizado imediatamente. Pode ficar sem uso se o usuário cancelar a operação principal. |

**Opção B aprovada em 31/12/2026.** Antes da criação, informar “Este cadastro ficará salvo mesmo se você cancelar a operação”. Quem só pesquisar ou cancelar o novo cadastro não grava nada. A criação não confirma uma conta, despesa, receita ou saldo inicial.

## Fluxo aprovado

- Preservar o preenchimento no [painel de trabalho](01-area-de-trabalho.md). Mostrar resultados autorizados antes de criar, com origem global ou privada quando aplicável. Oferecer reutilização e nunca mesclar por semelhança de nome.
- Para instituições, criar somente no espaço atual. Para categorias, validar direção e hierarquia. Para fornecedores, admitir nomes alternativos e categoria padrão opcional. Não alterar classificações históricas. A [mesclagem](../contracts/24-mesclagem.md) continua exigindo confirmação própria.
- Validar as permissões de criação separadamente das permissões do formulário principal. Retornar ao campo com o item salvo selecionado. Em falha, preservar o rascunho autorizado. Se a resposta se perder, verificar a [intenção](../contracts/01-gravacoes.md) antes de repetir.
- Ao confirmar a operação principal, revalidar espaço, acesso e disponibilidade do cadastro. Se ele tiver sido arquivado ou o acesso revogado, pedir nova seleção sem expor dados restritos. Cancelar a operação não desfaz um cadastro confirmado.

A [PB-23](../contracts/23-cadastros.md) detalha a pesquisa e a criação. A [PB-06](../contracts/06-operacoes.md) mantém o fornecedor livre ou ausente como alternativas ao vínculo na despesa.

## Exemplo fictício

O usuário cria o fornecedor “Mercado do Bairro” enquanto registra uma despesa e depois cancela a despesa. Na opção B, o fornecedor permanece disponível para quem tiver acesso no espaço. Nenhuma despesa é criada e o saldo permanece igual.
