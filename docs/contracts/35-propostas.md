# PB-35 — Gravação de operações financeiras selecionadas no assistente

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [questão 13](../features/PENDING.md) permite confirmar juntas operações independentes selecionadas na prévia. O [ADR-046](../adr/ADR-046.md) exige nova confirmação quando os efeitos mudam. Itens ambíguos ou desmarcados ficam fora da seleção. Uma transferência permanece indivisível. A decisão trata de uma falha durante a gravação de operações já revisadas e confirmadas em conjunto no domínio Financial.

| Opção | Gravação | Consequência |
|---|---|---|
| A · Por operação independente | Após validar a seleção, gravar cada operação separadamente e indicar quais foram concluídas. | Preserva os registros concluídos antes de uma falha. O efeito total pode ficar diferente da prévia. |
| B · Seleção inteira | Gravar as operações selecionadas em uma única transação. | Mantém o efeito financeiro confirmado. Se uma gravação falhar, o conjunto continua sem aplicação e precisa ser retomado. |

## Decisão aprovada · 30/12/2026

**Opção B.** Se o usuário confirmar uma receita de R$ 500 e uma despesa de R$ 150, o efeito conjunto esperado é de R$ 350 na mesma conta. Se a gravação da despesa falhar antes da conclusão da transação, a receita também fica sem registro. O usuário ainda pode escolher uma seleção menor em nova prévia.

### Contrato aprovado

Chamadas unárias de Financial para o desktop autenticado. Usar os [tipos comuns](04-compatibilidade.md) e ProposalRef da [PB-16](16-respostas.md). O modelo não recebe acesso ao método de confirmação. O recorte cobre receitas, despesas e transferências imediatas da [PB-06](06-operacoes.md) do mesmo workspace. A [configuração inicial](17-configuracao.md) mantém seu fluxo próprio.

- PreviewSelectedOperations recebe 1 · workspace_id string UUID e 2 · selected lista obrigatória de referências versionadas distintas de uma mesma proposta consolidada. Exigir ao menos uma operação completa, independente e autorizada. Recusar itens ambíguos, expirados ou substituídos. Limitar a seleção à capacidade configurada de uma transação curta. Se excedida, pedir nova seleção sem dividir a confirmação silenciosamente.
- Retornar 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · operations lista das operações tipadas com referência, contas, descrição, natureza, datas e valores e 4 · impacts lista de saldos antes e depois por conta e moeda. Financial recalcula a seleção inteira. Alterar a seleção invalida a prévia anterior. Exigir exibição completa conforme o [ADR-275](../adr/ADR-275.md).
- ConfirmSelectedOperations recebe 1 · context WriteContext e 2 · preview_id string UUID. Vincular a prévia ao usuário, workspace, referências, versões e efeitos exibidos. Revalidar permissões, contas, períodos, dependências e validade na gravação. Se os efeitos mudarem, exigir nova prévia e confirmação. Se o acesso for revogado, recusar sem revelar dados protegidos.
- Retornar 1 · confirmation_id string UUID e 2 · results lista de pares 1 · proposal ProposalRef e 2 · operation_id string UUID. Gravar efeitos, vínculos, recibo e eventos na mesma transação. Impedir reutilização da mesma versão em outra confirmação. Em perda de resposta, consultar o recibo pela [PB-01](01-gravacoes.md) antes de repetir a intenção. Uma desconexão não comprova falha da gravação.

### Seleção após esclarecimento · [UX-17](../ux/17-esclarecimentos.md)

Uma resposta na [PB-16](16-respostas.md) não confirma operações. Excluir pendências e itens já aplicados da seleção executável. Recalcular os efeitos dos itens escolhidos após cada mudança. Manter a identidade dos itens confirmados mesmo que a versão do rascunho avance. Antes de uma nova seleção, resolver resultados incertos da confirmação anterior.

### Persistência e verificações previstas

GetSelectedOperationsOutcome recebe 1 · workspace_id e 2 · idempotency_key strings da confirmação original. Derivar o usuário da sessão e fixar o método de origem em ConfirmSelectedOperations. Retornar 1 · outcome conforme a PB-01, 2 · confirmation_id string UUID e 3 · results no formato da confirmação somente em sucesso autorizado, e 4 · reason_code string apenas em rejeição definitiva. Revalidar acesso ao conjunto inteiro. UNKNOWN ou indisponibilidade mantém a pendência, sem reenvio automático. Antes de validar a expiração da prévia em uma repetição, verificar se já existe recibo autorizado para a mesma intenção e conteúdo.

Em financial.proposal_confirmations, usar id UUID primário como confirmation_id e unicidade por workspace_id, user_id, método e chave da intenção. Aplicar os tipos, comparação de conteúdo, estados e retenção da PB-01. Usar a referência à prévia no conteúdo comparado. O vínculo com as operações de sucesso ocorre pelos itens do grupo. Uma rejeição definitiva não possui itens gravados. Uma falha transitória não encerra a intenção.

Em financial.operation_previews, manter id UUID primário, workspace_id e user_id UUID, seleção versionada, referências aos efeitos calculados e expires_at TIMESTAMPTZ obrigatório indexado para descarte. Em financial.confirmed_proposal_items, exigir unicidade por workspace, proposta individual e versão BIGINT positiva. Vincular cada item à confirmação e à operação por chaves compostas com workspace_id. Preservar autoria e posição original com índice único por espaço, confirmação e posição. Preservar o recibo após descarte da prévia.

Simular falha na segunda operação e verificar ausência de efeitos e eventos da primeira. Perder a resposta após a confirmação e recuperar os mesmos dois identificadores. Tentar confirmar a mesma versão em duas sessões. Revogar o acesso ao destino de uma transferência e verificar que nenhum item selecionado foi gravado.

No exemplo da UX-17, confirmar somente o mercado de R$ 150 e deixar a farmácia de R$ 40 pendente. Ao esclarecer a conta da farmácia, conferir a prévia de uma única despesa de R$ 40. Repetir com descrições e valores iguais em itens distintos, conta revogada e resposta atrasada.
