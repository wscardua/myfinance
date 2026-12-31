# PB-04 — Compatibilidade dos clientes e tipos comuns

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

A [ARQ-03](../architecture/ARQ-03-grpc.md) define Protobuf, Buf, tipos financeiros compartilhados, erros seguros e evolução aditiva. O [ADR-298](../adr/ADR-298.md) exige que o servidor aplique a versão mínima do desktop inclusive em sessões abertas. A [matriz de instalação](../adr/ADR-302.md) continua separada da compatibilidade da API. A decisão é como o cliente identifica operações opcionais disponíveis durante uma atualização gradual.

| Opção | Mecanismo | Consequência |
|---|---|---|
| A · Versão | Cada cliente associa as versões do servidor às operações disponíveis. | Dispensa uma consulta específica. Exige sincronizar a matriz nos clientes e distinguir ambientes com versões iguais e recursos diferentes. |
| B · Versão e capacidades | O servidor informa quais operações opcionais estão disponíveis para a versão e o contexto atuais. | Permite ativação gradual e reversão sem redistribuir clientes compatíveis. Exige atualizar a informação e tratar sua indisponibilidade. |

## Decisão aprovada · 30/12/2026

**Opção B.** Combinar a versão do cliente com as capacidades disponíveis no contexto atual. Usar uma consulta unária GetClientCapabilities no serviço existente de cada superfície, com mensagens comuns em finance.common.v1. Restringir a resposta às funções conhecidas e aplicáveis ao cliente autenticado. Separar portal administrativo e desktop. A lista orienta a interface. O servidor verifica versão, autorização, escopo, recurso e disponibilidade a cada operação, inclusive após revogação.

| Mensagem | Campo | Tipo e regra |
|---|---|---|
| GetClientCapabilitiesRequest | 1 · workspace_id | string UUID opcional. Exigir para funções do espaço. Sem o campo, consultar apenas o contexto global permitido. |
| GetClientCapabilitiesResponse | 1 · capabilities | repeated string de identificadores estáveis e distintos. Ausência de um identificador desabilita a função opcional correspondente. |
| GetClientCapabilitiesResponse | 2 · revision | string opaca obrigatória que identifica a configuração consultada. Não serve como credencial. |

- Usar a versão do cliente e a sessão dos metadados. Consultar após autenticação, troca de espaço e reconexão. Descartar resultados atrasados de outro contexto. Se a consulta falhar, manter somente o conjunto básico já compatível e autorizado. Ignorar capacidades desconhecidas. Clientes anteriores continuam sujeitos à versão mínima. Uma falha de autenticação ou revogação impede o uso de permissões em cache.
- Se uma função for retirada durante o uso, recusar novas operações com FAILED_PRECONDITION e CAPABILITY_UNAVAILABLE após validar acesso. Renovar a consulta sem repetir gravações. Em bloqueio de versão, usar CLIENT_UPDATE_REQUIRED e preservar a revisão de pendências, o download e a instalação conforme o ADR-298.
- Derivar a resposta das [configurações vigentes](../data-model/20-configuracoes.md) e permissões atuais. Manter a resposta transitória, sem nova tabela de permissões ou serviço adicional. Não divulgar configurações internas, nomes de provedores ou ferramentas administrativas ao usuário comum.

### Tipos e erros compartilhados

| Mensagem | Campos numerados e presença | Validação e persistência |
|---|---|---|
| Money | 1 · amount e 2 · currency, strings obrigatórias | Decimal exato e código monetário. Usar NUMERIC e preservar a moeda conforme a [MD-06](../data-model/06-precisao.md). |
| ExchangeRate | 1 · source_currency, 2 · target_currency e 3 · rate, strings obrigatórias | Moedas de origem e destino e taxa decimal positiva. Preservar o sentido da conversão e a precisão da [MD-08](../data-model/08-cotacoes.md). |
| AssetQuantity | 1 · asset_id e 2 · quantity, strings obrigatórias | UUID do ativo e decimal validado pela escala aplicável conforme o [ADR-051](../adr/ADR-051.md). Validar o sinal conforme a operação. |
| CivilDate | 1 · year, 2 · month e 3 · day, int32 obrigatórios | Validar a data completa e mapear para DATE. Para instantes, usar google.protobuf.Timestamp e TIMESTAMPTZ. |
| ErrorDetail | 1 · reason_code e 2 · request_id, strings obrigatórias quando o servidor emitir o detalhe | Código estável e referência de rastreamento. Não persistir cópias do pedido no erro. Preservar o ConflictDetail especializado da [PB-02](02-conflitos.md) com o mesmo motivo. |

Usar ponto decimal sem separador de milhares, sem expoente e sem arredondamento implícito. Distinguir ausência de zero. Rejeitar entradas inválidas com INVALID_ARGUMENT. Um cliente que desconheça o motivo usa o status gRPC e uma mensagem segura. Em resultado incerto, aplicar a [PB-01](01-gravacoes.md).

### Critérios de compatibilidade para a implementação

- Reservar números e nomes removidos, evitar novos campos obrigatórios em mensagens publicadas e versionar mudanças incompatíveis. Prever validação com Buf e testes entre clientes e servidores de versões diferentes.
- Confirmar que um cliente antigo ignora capacidades desconhecidas e que um cliente novo mantém o fluxo básico se o servidor anterior não oferecer a consulta. Simular retirada de uma capacidade com tela aberta e verificar que nenhuma gravação é repetida.
- Conferir a transmissão de uma quantidade de criptoativo inferior a um centavo em valor monetário, uma data civil em fusos diferentes e um erro sem dados privados. Os casos são previstos para desenvolvimento.
