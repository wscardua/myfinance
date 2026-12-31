# PB-16 — Entrega de respostas do assistente

**Opção B aprovada** · v1.3 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [ARQ-03](../architecture/ARQ-03-grpc.md) prevê transmissão estruturada de progresso e respostas. Os [guardrails da ARQ-06](../adr/ADR-089.md) exigem validação de valores, fontes, permissões e ferramentas no servidor. A escolha trata de quando exibir o conteúdo ao usuário. As duas opções permitem mostrar o progresso desde o início.

| Opção | Entrega do conteúdo | Consequência |
|---|---|---|
| A · Resposta completa | Liberar o texto após validar toda a resposta. | Simplifica a revisão conjunta de conclusões e ressalvas. O usuário aguarda o fim do processamento para começar a leitura. |
| B · Blocos validados | Liberar cada parte independente após conferir seu conteúdo e as fontes necessárias. | Permite ler resultados parciais mais cedo. Exige identificar dependências e aguardar a validação conjunta quando uma ressalva puder mudar o sentido. |

## Decisão aprovada · 30/12/2026

**Opção B.** Exibir primeiro os resultados independentes já verificados. Uma conclusão que dependa de outras partes aguarda a conferência do conjunto. Se houver dúvida sobre a independência dos blocos, aguardar a resposta completa. Nunca enviar texto bruto do provedor diretamente ao cliente.

### Contrato aprovado

A [FEATURE 22](../features/FEATURE-22.md) usa Assist com fluxo do servidor. Usar mensagens comuns ao chat e à [configuração inicial opcional](../adr/ADR-088.md). Os campos são obrigatórios salvo indicação contrária.

| Mensagem | Campos numerados | Regra |
|---|---|---|
| AssistRequest | 1 · workspace_id string UUID, 2 · intent_key string, 3 · purpose enum, 4 · input string, 5 · conversation_id string UUID opcional | Derivar o usuário da sessão. Validar finalidade, conteúdo, escopo e limites antes de iniciar a execução. |
| AssistEvent | 1 · interaction_id string UUID, 2 · sequence int64 positivo, 3 · kind enum, 4 · block ValidatedBlock, 5 · proposal ProposalRef, 6 · status SafeStatus ou 7 · clarification ItemClarification | Escolher um único conteúdo compatível com o evento. Ordenar por interação e sequência. Não revelar instruções internas, argumentos privados ou raciocínio do modelo. |
| ValidatedBlock | 1 · text string, 2 · sources repeated SourceRef | Emitir RESPONSE_DELTA apenas para uma unidade de sentido validada. Incluir ressalvas e fontes correspondentes no mesmo bloco. |
| SourceRef | 1 · document_id e 2 · version_id strings UUID, 3 · pages repeated int32 positivos | Identificar as [fontes autorizadas](../adr/ADR-079.md) quando aplicável. Abrir trechos e originais pelos controles da [PB-15](15-consulta-documental.md). |
| ProposalRef | 1 · proposal_id string UUID, 2 · version int64 positivo | ACTION_PROPOSED remete à prévia do domínio responsável. Exigir [confirmação explícita da versão](../adr/ADR-046.md) em chamada separada. |
| SafeStatus | 1 · code string, 2 · partial bool | Informar andamento ou conclusão. Distinguir resposta completa, parcial e indisponível. |

- Revalidar a sessão, o workspace, cada recurso e a etapa ativa antes de cada envio. Aplicar a [matriz de privacidade](../adr/ADR-067.md) e tratar conteúdo documental como dado. Bloquear a parte sem suporte. Se o acesso for revogado, interromper o fluxo e retirar os resultados afetados.
- Somente os domínios responsáveis calculam valores e validam propostas. O progresso e a entrega de texto não executam alterações. Uma proposta só pode ser apresentada depois de validar todas as suas dependências.
- Se o provedor falhar, preservar resultados determinísticos autorizados, explicar a limitação e oferecer o [formulário manual](../adr/ADR-069.md) quando aplicável. Após o aceite, invalidar a etapa anterior e [descartar respostas tardias](../adr/ADR-070.md). Não reabrir a interação nem preencher campos manualmente editados.
- Em desconexão, identificar a intenção original e consultar o estado autorizado antes de repetir chamadas. Ignorar eventos duplicados pela combinação de interação e sequência. Se uma sequência faltar, não apresentar a resposta como completa. Uma retransmissão não cria nova tentativa cobrável. Cada nova chamada ao provedor respeita as [reservas de cota](../data-model/16-consumo-ia.md) e os limites acumulados.

### Esclarecimento por item · [UX-17](../ux/17-esclarecimentos.md)

| Mensagem ou RPC | Campos numerados | Regra |
|---|---|---|
| ItemClarification | 1 · conversation_id string UUID, 2 · draft ProposalRef, 3 · item_id string UUID, 4 · field enum, 5 · options repeated ClarificationOption | Emitir CLARIFICATION_REQUIRED para o campo pendente da versão do rascunho. A referência identifica o pedido em preparação e não autoriza confirmação. |
| ClarificationOption | 1 · account_id string UUID, 2 · label string | Usar apenas apelido ou nome autorizado suficiente para distinguir as contas. Omitir saldo e número completo. |
| ResolveItemClarification | 1 · workspace_id e 2 · conversation_id strings UUID, 3 · draft ProposalRef, 4 · item_id string UUID, 5 · field enum, 6 · intent_key string, 7 · account_id string UUID ou 8 · text string | Exigir exatamente uma resposta. Derivar o usuário da sessão. Retornar a referência atualizada e eventuais pendências por item. Adiar mantém a pendência sem enviar escolha. |

Aplicar o [ADR-066](../adr/ADR-066.md). Gerar opções no servidor pelos contratos autorizados, sem repassar a lista ao provedor externo. Com muitas alternativas ou nomes indistinguíveis, pedir detalhe adicional. Conferir conversa, versão, titular, espaço, item, campo e acesso atual à conta. Recusar resposta tardia e revalidar opções sem revelar recursos restritos. A resposta por texto passa pelas mesmas verificações. Se ainda houver ambiguidade, manter a pendência.

Preservar a identidade dos itens independentes. Invalidar prévias afetadas e descartar retornos de versões anteriores. Só encaminhar referências completas e autorizadas à [PB-35](35-propostas.md). Proteger a conversa e a proposta conforme o [ADR-275](../adr/ADR-275.md).

### Correspondência física aprovada

Em intelligence.interactions, usar id UUID primário, workspace_id e user_id UUID, intent_key TEXT, finalidade e estado TEXT, etapa vigente e última sequência BIGINT obrigatórios. Garantir unicidade por workspace, usuário, finalidade e intenção. Usar referências às versões de fontes, políticas e tentativas aplicáveis. Não persistir fragmentos brutos do provedor nem copiar conteúdo privado para logs ou auditoria. A sequência registra progresso e não garante recuperação integral do texto.

A [PB-35](35-propostas.md) detalha a prévia e a confirmação conjunta de referências selecionadas. Retomar a entrega da resposta do assistente não reenvia a confirmação financeira.

### Verificações previstas

1. Conferir um saldo com Financial enquanto o assistente investiga um contrato. Exibir o saldo validado se for independente. Reter uma conclusão sobre multa até verificar a cláusula e suas exceções.
2. Revogar acesso ao contrato antes da entrega. Impedir o envio do trecho, da conclusão e de propostas dependentes. Revalidar a autorização antes de retomar.
3. Aceitar a continuação manual durante a configuração inicial. Descartar uma resposta tardia, preservar os campos editados e conferir a contabilização da tentativa uma única vez.
4. Interromper o fluxo após um bloco validado e repetir o último evento. Conferir que o cliente não duplica o bloco, não presume conclusão e não solicita outra execução do modelo para recuperar o estado.
