# PB-31 — Validação de cotações públicas atípicas

**Opção B aprovada** · v1.4 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-087](../adr/ADR-087.md) atribui a coleta diária a Automation e a validação a Financial. O [MCP administrativo](../adr/ADR-086.md) pode solicitar nova coleta autorizada. O agente não publica preços. A [MD-08](../data-model/08-cotacoes.md) separa históricos públicos e privados. A decisão original abrange apenas variações atípicas de referências públicas automáticas que passaram nas demais validações.

| Opção | Tratamento da variação | Consequência |
|---|---|---|
| A · Revisão manual | Aguardar decisão do administrador geral em todos os casos sinalizados. | Dispensa consulta adicional. Pode atrasar a atualização em dias de alta volatilidade. |
| B · Conferência independente | Financial compara a observação com outra fonte independente já autorizada. Se os dados forem comparáveis e concordarem dentro da tolerância aprovada, liberar a observação original. Nos demais casos, pedir revisão ao administrador geral. | Reduz revisões manuais. A consulta adicional pode consumir cota e gerar custo. |

## Decisão aprovada · 30/12/2026

**Opção B.** Restringir a conferência automática a fontes com licença, independência, orçamento e limites verificados. Reutilizar uma observação elegível já coletada quando possível. Se faltar política válida, fonte independente ou capacidade autorizada, manter pendente para revisão. Fontes, limites de variação, tolerância entre fontes e janela de comparação ainda precisam ser especificados. A decisão não autoriza contratação.

- Exigir mesmo instrumento, rede aplicável, unidade, moeda, sentido do par, finalidade e referência temporal comparável. Duas APIs com a mesma origem de dados não constituem confirmação independente. Divergência de identidade, inconsistência de unidade ou preço inválido impede liberação automática.
- Preservar a prioridade das referências manuais privadas. Enquanto houver pendência, aplicar as regras de [contingência cambial](../adr/ADR-036.md) e [validade patrimonial](../business-rules/01-nucleo-financeiro.md). Sem referência elegível, sinalizar avaliação parcial. Nunca disparar alertas com observações pendentes ou defasadas. Preservar liquidações e avaliações históricas.
- Registrar o instante em que a observação se tornou elegível. Uma confirmação posterior não modifica uma consulta com corte de conhecimento anterior. Não calcular média entre provedores.

### Contrato aprovado

Chamadas unárias internas de Financial. Campos obrigatórios salvo indicação contrária. Exigir identidade de serviço restrita à rotina ou sessão administrativa com permissão específica. Não transmitir dados de usuários, carteiras ou posições.

- CheckPublicQuote recebe 1 · observation_id string UUID, 2 · policy_version int64 positiva e 3 · comparison_id string UUID opcional. Automation fornece referências públicas versionadas. Financial verifica a política vigente e as observações originais, sem aceitar preço livre. Retornar 1 · review_id string UUID, 2 · status enum, 3 · reason enum e 4 · version int64 positiva. Distinguir elegível, pendente e rejeitada.
- ResolvePublicQuoteReview recebe 1 · review_id string UUID, 2 · version int64 positiva, 3 · decision enum de aprovação ou rejeição, 4 · reason string não vazia e 5 · idempotency_key string. Reservar ao administrador geral no portal. Impedir a chamada pelos agentes e pelo MCP de usuário. Revalidar política e observação. Uma correção da fonte exige nova revisão da versão correspondente. Impedir aprovação de referência inválida. Retornar o mesmo formato de CheckPublicQuote.
- Revalidar a autorização antes de recuperar o resultado de uma tentativa. Recusar versão superada e impedir publicação duplicada na disputa entre rotina automática e revisão manual.

### Capacidade para conferência · opção B da [UX-26](../ux/26-consultas-cotacoes.md) aprovada em 31/12/2026

Administration publica a [política versionada](../data-model/20-configuracoes.md) após confirmação do administrador geral. Exibir a vigência, unidade, período, limite, consumo, reservas, capacidade protegida restante, teto adicional e saldo efetivo. Conferir a versão esperada e auditar alterações. Dados indisponíveis impedem nova consulta extra. Não usar o orçamento de IA como cota da fonte.

Automation controla as [reservas](../data-model/18-filas.md) antes da chamada externa. Para cada limite aplicável calcular, na unidade contratada, o menor dos dois saldos abaixo, com piso zero.

- Limite geral menos consumo total, reservas abertas e parcela da coleta programada ainda protegida sem reserva.
- Teto adicional menos consumo extra e reservas extras abertas.

Exigir saldo suficiente para o custo máximo da tentativa em cada limite, licença e orçamento autorizados. Reutilizar dados elegíveis antes de gastar. Negar consultas extras se o custo não puder ser limitado. Encerrar a transação antes de chamar o provedor. Revalidar vigência, autorização e capacidade nas retomadas. Não duplicar uma reserva ao repetir o pedido. Se uma nova tentativa puder ser cobrada separadamente, exigir nova capacidade. Em caso de dúvida sobre cobrança, manter a reserva até conciliação conforme o [ADR-149](../adr/ADR-149.md).

Financial mantém CheckPublicQuote e ResolvePublicQuoteReview. Sem comparação suficiente, preservar a revisão pendente com motivo e horário no portal. Nenhum limite autoriza o agente a publicar ou aprovar a cotação. As chamadas de coleta diária continuam sujeitas à cota geral.

### Persistência e verificações previstas

Em financial.public_quote_reviews, manter id UUID primário, referências à observação e à comparação opcional, versões positivas da política e da revisão, estado, motivo, responsável e instante TIMESTAMPTZ. Indexar pendências por estado e data. Preservar a trilha das decisões e publicar uma única vez cada revisão elegível em financial.public_quotes na mesma transação da decisão.

Verificar que uma variação atípica captada por duas APIs do mesmo provedor original permanece pendente. Se a cota estiver esgotada e faltar comparação elegível já coletada, encaminhar à revisão sem consultar outra API. Recusar tentativas de aprovação pelo MCP administrativo.

Verificar concordância independente, origem comum, ativo homônimo em outra rede, ausência de segunda fonte, cota esgotada e correção durante a revisão. Conferir que a repetição do pedido não duplica a publicação e que a consulta anterior à liberação mantém o resultado original.

### Referências manuais privadas · [UX-36](../ux/36-cotacoes-manuais.md) aprovada em 31/12/2026

Chamadas unárias de Financial para o usuário autorizado do espaço, separadas de CheckPublicQuote e ResolvePublicQuoteReview. Aplicar os [tipos comuns](04-compatibilidade.md). Campos obrigatórios salvo indicação contrária.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewManualQuote | 1 · workspace_id string UUID, 2 · base_currency string ou 3 · asset_id string UUID em seleção exclusiva, 4 · quote_currency string, 5 · unit string, 6 · purpose enum, 7 · rate string decimal, 8 · source string, 9 · reference_at Timestamp, 10 · valid_from Timestamp e 11 · valid_until Timestamp opcional | Validar valor positivo finito, precisão, unidade, sentido do par ou identidade e rede do ativo confirmado. Não aceitar taxas de liquidação neste método. |
| ManualQuoteSegment | 1 · start Timestamp, 2 · end Timestamp opcional, 3 · rate string decimal, 4 · reference_at Timestamp, 5 · source string, 6 · quote_id string UUID e 7 · version int64 positiva opcionais em conjunto | Início inclusivo e fim exclusivo. Identificar cada referência existente. A proposta ainda não publicada não recebe identificador de observação. |
| ManualQuotePreview | 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · before e 4 · after listas de ManualQuoteSegment, 5 · warnings lista de códigos e 6 · can_confirm bool | Comparar o intervalo proposto e os trechos preservados. Mostrar o impacto apenas em avaliações autorizadas. Não divulgar referências sem acesso. |
| ConfirmManualQuote | 1 · context [WriteContext](06-operacoes.md), 2 · preview_id string UUID | Exigir confirmação da prévia do mesmo usuário e espaço. Retornar 1 · quote_id string UUID, 2 · version int64 positiva e 3 · known_at Timestamp. |

- Consultar todos os segmentos manuais conflitantes da [MD-08](../data-model/08-cotacoes.md). Remover da prévia futura apenas a interseção com cada segmento e incluir a proposta uma vez. Intervalos adjacentes não conflitam. Não alterar referências automáticas, públicas ou de outro escopo.
- Serializar por espaço e escopo. Revalidar acesso a todas as referências, prazo, versões e conjunto de conflitos, inclusive novas inserções. Em conflito concorrente, exigir nova revisão. Sem permissão, recusar sem expor os dados protegidos. Gravar observação, vigências, intenção, auditoria e evento na mesma transação. Repetir a intenção pela [PB-01](01-gravacoes.md) sem publicar outra versão.
- Aplicar os cortes de efeito e conhecimento, a validade do preço e do câmbio e a prioridade de seleção no instante consultado. Não alterar caixa, posições ou liquidações. Não gerar alertas retroativos nem estender a validade de uma cotação antiga.
- Verificar substituição parcial, integral, adjacente e sobre várias vigências, corte anterior e posterior, edição simultânea e perda de acesso. Com a proposta das 11h às 13h, conferir o novo preço às 11h e a referência anterior às 13h, se ainda elegível.

### Moeda de referência do espaço · [UX-45](../ux/45-moeda-referencia.md) aprovada em 31/12/2026

Financial verifica a autorização de configuração do espaço e calcula a cobertura apenas das posições permitidas no corte. Não revelar quantidades, valores ou lacunas de recursos restritos.

| Método ou mensagem | Campos numerados | Regra |
|---|---|---|
| PreviewReferenceCurrencyChange | 1 · workspace_id string UUID, 2 · target_currency string, 3 · expected_version int64 positiva | Exigir moeda habilitada distinta da atual. Retornar ReferenceCurrencyPreview. |
| ReferenceCurrencyPreview | 1 · preview_id string UUID, 2 · current_currency e 3 · target_currency strings, 4 · as_of Timestamp, 5 · coverage enum, 6 · subtotal Money opcional, 7 · unconverted repeated Money, 8 · stale bool, 9 · expires_at Timestamp, 10 · missing_positions repeated UnconvertedPosition | Cobertura 0 indefinida bloqueia. 1 completa, 2 parcial e 3 indisponível permitem confirmação explícita. Mostrar aviso de defasagem independentemente da cobertura. Agrupar valores sem taxa por moeda de origem e discriminar as posições na revisão pelo campo 10. |
| UnconvertedPosition | 1 · position_id string UUID, 2 · native_amount Money | Incluir somente posições autorizadas sem conversão. Não somar novamente os agrupamentos. |
| ConfirmReferenceCurrencyChange | 1 · context WriteContext da [PB-06](06-operacoes.md), 2 · preview_id string UUID | Revalidar autor, espaço, autorização, moeda habilitada, prazo, versão, posições e taxas. Se a composição mudou, exigir nova prévia. Retornar 1 · version int64 positiva. |

O subtotal inclui somente posições avaliáveis na moeda de destino. Omiti-lo se nenhuma for avaliável. Uma posição já na moeda pretendida dispensa taxa. Seguir a [MD-08](../data-model/08-cotacoes.md) e a [PB-01](01-gravacoes.md) para gravação e repetição autorizada. Revalidar propostas pendentes na [PB-17](17-configuracao.md) pela versão vigente, mesmo antes da entrega do evento.

**Verificações previstas.** Conferir cobertura completa, parcial, indisponível e taxa defasada. Testar nova cotação entre prévia e confirmação, revogação de acesso, repetição após desconexão e preservação das liquidações e análises históricas.
