# PB-31 — Validação de cotações públicas atípicas

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-087](../adr/ADR-087.md) atribui a coleta diária a Automation e a validação a Financial. O [MCP administrativo](../adr/ADR-086.md) pode solicitar nova coleta autorizada. O agente não publica preços. A [MD-08](../data-model/08-cotacoes.md) separa históricos públicos e privados. Esta decisão abrange apenas variações atípicas de referências públicas automáticas que passaram nas demais validações.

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
