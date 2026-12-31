# PB-18 — Ferramentas MCP do usuário e da administração

**Opção B aprovada** · v1.1 · 30/12/2026 · [Etapa 8](INDEX.md)

## Base aprovada

O [ADR-086](../adr/ADR-086.md) separa as interfaces MCP, credenciais e permissões do usuário e da administração. O [catálogo versionado](../adr/ADR-064.md) e a [validação no servidor](../adr/ADR-065.md) são comuns. A escolha trata de como definir as ferramentas dentro de cada interface.

| Opção | Contrato | Consequência |
|---|---|---|
| A · Por área | Expor uma ferramenta por área com ações enumeradas e entradas específicas por ação. | Reduz o número de ferramentas. A seleção, a autorização e a auditoria precisam distinguir cada variante. |
| B · Por finalidade | Expor uma ferramenta para cada operação autorizada, com entradas, saída e efeito próprios. | Facilita limitar o acesso e testar cada ação. Exige manter mais contratos no catálogo. |

## Decisão aprovada · 30/12/2026

**Opção B.** Expor uma ferramenta específica para cada finalidade. Manter as duas interfaces no backend modular. Selecionar somente as ferramentas necessárias à etapa atual. Os nomes abaixo são exemplos de contratos. Não criar um serviço por ferramenta. Os adaptadores MCP usam os contratos públicos dos domínios e os [tipos da PB-04](04-compatibilidade.md).

### Primeiro conjunto aprovado

| Interface e ferramenta | Entrada e resposta permitidas | Limites |
|---|---|---|
| Usuário · ConsultarSaldo | Referência à conta e data. Retornar saldo autorizado com moeda e instante de referência. | Financial calcula. Verificar conta e finalidade. Aplicar a política de privacidade antes de fornecer valores ao modelo. |
| Usuário · LocalizarDocumentos | Consulta e filtros autorizados. Retornar referências permitidas de Documents. | Respeitar [versões e perfis](15-consulta-documental.md). Não liberar acesso ao original pela referência. |
| Usuário · SimularCompra | Valor, moeda e condições da hipótese. Retornar comparação autorizada de Planning. | Preservar a separação entre cenários e movimentos efetivos. |
| Usuário · PrepararDespesa | Dados da intenção e referências autorizadas. Retornar [ProposalRef](16-respostas.md) para a interface de revisão. | Sem método de confirmação acessível ao modelo. Exigir [prévia atual e ação explícita do usuário](../adr/ADR-046.md). |
| Administração · ConsultarColeta | Rotina autorizada e data. Retornar estado, horário e motivo seguro de eventual falha. | Excluir carteiras, posições, documentos e identificadores privados dos usuários. |
| Administração · PrepararNovaColeta | Referência da rotina e execução original. Retornar prévia limitada à execução elegível. | Aplicar a [revisão administrativa](../adr/ADR-170.md) quando exigida. A preparação não executa o reprocessamento. |
| Administração · ConsultarConsumo | Período, finalidade e filtros operacionais autorizados. Retornar totais agregados e pendências de conciliação. | Não expor conversas, feedback privado ou credenciais. Preservar as [cotas e reservas](../data-model/16-consumo-ia.md). |
| Administração · ConsultarFalhasOperacionais | Rotina autorizada, período e situação. Retornar referência da execução, categoria segura do erro, tentativas e instante da última falha. | Somente leitura da [fila de falhas](../adr/ADR-168.md). Não revelar dados privados, credenciais ou respostas brutas. Não iniciar reprocessamento nem alterar chamados de suporte. |

### Contrato interno aprovado

Os campos numerados abaixo pertencem ao contrato interno entre adaptador e orquestrador. Não alteram o protocolo MCP. O servidor deriva interface, identidade, workspace aplicável e rotina da sessão ou identidade de serviço. Recusar parâmetros que tentem substituir esse contexto.

| Mensagem | Campos e presença | Regra |
|---|---|---|
| ToolSelection | 1 · step_id UUID em string, 2 · tools repeated ToolRef | Gerar no servidor por etapa, finalidade, disponibilidade e autorização atual. |
| ToolRef | 1 · tool_id string, 2 · version int64 positiva | Identificar o esquema e a versão exatos. Conferir novamente antes da execução. |
| ToolInvocation | 1 · step_id string UUID, 2 · tool ToolRef, 3 · intent_key string, 4 · input mensagem tipada da ferramenta | Exigir todos os campos. Recusar combinações incompatíveis, campos extras e ferramentas fora da seleção. |
| ToolResult | 1 · tool ToolRef, 2 · outcome enum, 3 · output tipado ou 4 · error ErrorDetail | Validar a saída e entregar somente os campos permitidos. Não devolver erros internos ou conteúdo privado bruto. |

- Aplicar os [guardrails](../adr/ADR-089.md), a [matriz de privacidade](../adr/ADR-067.md) e os limites acumulados inclusive nas tentativas repetidas. Uma seleção anterior não mantém acesso revogado. Resumos documentais [sem ferramentas](../adr/ADR-231.md) recebem seleção vazia.
- A [coleta diária de câmbio e criptoativos](../adr/ADR-087.md) continua agendada por Automation, com identidade própria, APIs autorizadas e validação por Financial. Não depende do modelo. Uma consulta ou prévia administrativa não publica cotações.
- Reutilizar o catálogo de Intelligence e a [auditoria da MD-19](../data-model/19-auditoria.md). Registrar interface, identidade, ferramenta, versão, efeito, instante e resultado inclusive nas recusas. Não persistir a seleção temporária como permissão permanente.

### Verificações previstas

1. Usar a credencial de um proprietário de workspace na interface administrativa e recusar a chamada. Recusar também a consulta de saldo privado por um agente de coleta.
2. Retirar uma permissão após selecionar a ferramenta. Impedir a invocação direta e conferir a recusa na auditoria sem conteúdo privado.
3. Preparar uma despesa e tentar confirmá-la pelo modelo. Impedir a execução. Permitir a confirmação somente pela interface autorizada e com a versão vigente.
4. Com o provedor de IA indisponível, verificar a continuidade da coleta programada e a ausência de chamadas duplicadas após reconexão.
5. Consultar falhas de duas rotinas com autorização para apenas uma. Restringir resultados e totais à rotina autorizada. Verificar que a consulta não cria tarefas, não encerra revisões e não altera o atendimento de suporte.
