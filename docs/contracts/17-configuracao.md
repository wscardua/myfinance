# PB-17 — Revisão da configuração inicial

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-088](../adr/ADR-088.md) prevê configuração opcional do espaço pessoal já criado, com assistente ou formulário manual. A [revisão final](../adr/ADR-381.md) separa “A confirmar”, “Já aplicado” e “Etapas puladas”. A decisão trata da revisão necessária quando uma proposta muda antes da confirmação.

| Opção | Tratamento | Consequência |
|---|---|---|
| A · Revisão completa | Refazer a revisão de todas as propostas pendentes após qualquer alteração. | Simplifica o controle de versões. Repete a conferência de itens independentes. |
| B · Revisão por dependência | Reabrir a revisão das propostas alteradas e daquelas que dependem delas. Preservar escolhas ainda válidas. | Evita repetir etapas independentes. Exige rastrear dependências e ampliar a revisão quando houver incerteza. |

## Decisão aprovada · 30/12/2026

**Opção B.** Rever a proposta alterada e todas as dependências afetadas, inclusive indiretas. Preservar escolhas de revisão somente quando os dados, efeitos, permissões e dependências permanecerem válidos. Se o servidor não puder delimitar o impacto, exigir revisão completa das pendências. Toda aplicação exige confirmação explícita das versões atuais. Nenhuma escolha anterior autoriza uma gravação automática.

### Seleção de objetivos · [UX-04](../ux/04-objetivos.md) · 30/12/2026

Ao continuar, validar a seleção no servidor e salvar o rascunho na [ARQ-04](../architecture/ARQ-04-data.md). “Configurar depois” permite sair sem gravar uma seleção vazia. Recalcular o roteiro com um item por step_id, preservar etapas independentes e indicar a próxima etapa pertinente, se houver. Não aplicar mudanças financeiras nem gerar memórias a partir do rascunho.

Ao retomar ou trocar de modo, revalidar o titular e o espaço pessoal. Ignorar respostas de outro espaço ou de revisão anterior. A versão do rascunho controla a edição da etapa e a revisão do roteiro identifica o conjunto apresentado.

### Contratos aprovados

Usar as mesmas chamadas unárias no assistente e no formulário. O servidor deriva o titular da sessão e revalida o workspace e os recursos. Campos obrigatórios salvo indicação contrária.

| RPC ou mensagem | Campos numerados | Regra |
|---|---|---|
| GetSetupReview | 1 · workspace_id string UUID | Retornar 1 · revision int64 positiva, 2 · items repeated SetupItem, 3 · next_step_id string opcional, 4 · objectives SetupObjectives opcional. Consultar os domínios para identificar mudanças já aplicadas. |
| SetupItem | 1 · step_id string, 2 · state enum, 3 · proposal ProposalRef opcional da [PB-16](16-respostas.md), 4 · needs_review bool, 5 · changed_fields repeated string | Separar progresso de preenchimento e situação da proposta. Comparar somente os campos alterados com a [versão imediatamente anterior](../adr/ADR-384.md). |
| SetupObjectives | 1 · objectives repeated enum | Para step_id objectives, exigir uma ou mais escolhas distintas do catálogo vigente. Recusar valores desconhecidos. |
| SetupOpening | 1 · account_id string UUID, 2 · opening_date CivilDate, 3 · balance Money, 4 · account_version int64 positiva | Rascunho para conta já criada na [UX-05](../ux/05-saldo-inicial.md). Usar [PB-04](04-compatibilidade.md). Aceitar saldo com sinal, inclusive zero explícito. |
| SaveSetupDraft | 1 · workspace_id string UUID, 2 · step_id string, 3 · expected_version int64 opcional na criação, 4 · draft mensagem tipada por etapa, 5 · intent_key string | Retornar versão e instante de salvamento confirmados. Substituir rascunho existente somente após a [escolha explícita](../adr/ADR-377.md) do titular. Salvar não aplica propostas. |
| ConfirmSetupReview | 1 · workspace_id string UUID, 2 · revision int64 positiva, 3 · selected repeated ProposalRef, 4 · intent_key string | Conferir a seleção, as versões e os efeitos exibidos. Excluir itens já aplicados, etapas puladas e convites. Retornar o estado atualizado da revisão. |
| GetSetupOutcome | 1 · workspace_id string UUID, 2 · intent_key string | Recuperar o resultado autorizado da intenção sem executar novamente. Mostrar a [conclusão](../adr/ADR-385.md) apenas quando confirmada pelo servidor. |

- Após perda de resposta, consultar primeiro o resultado da intenção original. Para nova confirmação, ao detectar revisão desatualizada, aplicar a [PB-02](02-conflitos.md) antes de executar a seleção. Recarregar a revisão, destacar os itens afetados e exigir nova confirmação. A perda de acesso remove da resposta os dados e totais dependentes.
- Revalidar no domínio responsável cada [prévia financeira](../adr/ADR-046.md). Financial calcula os saldos iniciais. Preservar a identidade das operações e consultar o estado de cada item após falha. Convites exigem ação separada. A IA não confirma mudanças.
- Ao migrar para o formulário, descartar respostas tardias conforme o [ADR-070](../adr/ADR-070.md). Limitar a explicação externa da próxima etapa ao [contexto mínimo](../adr/ADR-228.md). Não solicitar credenciais bancárias ou chaves privadas.

### Correspondência física aprovada

Manter rascunhos privados por usuário, workspace e etapa, com uma única versão ativa, número BIGINT positivo e instante de salvamento TIMESTAMPTZ. Vincular cada proposta à versão revisada e às versões das fontes e propostas de que depende. Indexar os vínculos também pela dependência para localizar itens afetados. Consultar os resultados pelos contratos dos domínios, sem duplicar contas, saldos ou conteúdos da conversa. Preservar o controle de versão no [descarte de rascunhos](../adr/ADR-378.md).

### Abertura da conta · UX-05

Antes de confirmar a abertura, revalidar titular, conta de saldo, moeda, versão, data e [fechamento](29-fechamento.md). Alterar conta, data ou valor invalida a proposta anterior. A prévia calculada pelo motor distingue a abertura dos movimentos do próprio dia. Confirmar uma única vez conforme a [MD-05](../data-model/05-contas.md).

### Verificações previstas

1. Alterar a conta escolhida para receber o saldo inicial. Rever a conta e o saldo dependente, preservando a escolha de uma categoria independente. Confirmar que a versão anterior não pode ser aplicada.
2. Alterar a moeda de referência pela [UX-45](../ux/45-moeda-referencia.md) na [PB-31](31-cotacoes.md) e, se o impacto não puder ser delimitado, renovar a revisão completa das propostas pendentes. Preservar os registros já aplicados.
3. Perder a resposta da confirmação e retomar pelo formulário em outro dispositivo autorizado. Consultar os resultados sem duplicar conta ou saldo, enviar convite ou aplicar etapas puladas.
4. Alterar um item em outro dispositivo durante a revisão. Recusar a versão superada, atualizar a comparação e manter fora da execução as propostas já aplicadas, os rascunhos de etapas puladas e os convites.
