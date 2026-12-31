# Etapa 8 — Contratos Protobuf e gRPC

**PB-01 a PB-39 aprovadas · encerramento aprovado** · v1.42 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

Em 30/12/2026, o proprietário aprovou o [encerramento da etapa 7](../data-model/REVIEW.md) com a opção B. Completar os campos físicos pendentes junto a cada operação. Manter os oito domínios da [ARQ-02](../architecture/ARQ-02-backend.md), os contratos da [ARQ-03](../architecture/ARQ-03-grpc.md) e a [revisão aprovada](../architecture/REVIEW.md).

## Decisões e revisão

| Bloco | Especificação e dependências |
|---|---|
| Convenções comuns | [PB-01 · Consulta de gravações após perda de conexão](01-gravacoes.md) aprovada. [PB-02 · Conflitos de edição e releitura](02-conflitos.md) aprovada. [PB-03 · Paginação e estabilidade das listas](03-paginacao.md) aprovada. [PB-04 · Compatibilidade dos clientes e tipos comuns](04-compatibilidade.md) aprovada. [PB-23 · Edição de cadastros por campo](23-cadastros.md) aprovada. |
| Identity | [PB-05 · Sessões e abertura do workspace](05-sessoes.md) aprovada. Papéis e revogação de acesso durante chamadas e fluxos. |
| Financial e Planning | [PB-06 · Operações financeiras de escrita](06-operacoes.md) aprovada. [PB-07 · Confirmação de importações por lote](07-importacoes.md) aprovada. [PB-08 · Conciliação de múltiplos movimentos](08-conciliacao.md) aprovada. [PB-09 · Prévia de pagamentos, recebimentos e faturas](09-liquidacoes.md) aprovada. [PB-10 · Avaliação da carteira de criptoativos](10-carteira.md) aprovada. [PB-11 · Movimentações de criptoativos em etapas](11-movimentacoes.md) aprovada. [PB-12 · Antecipação de parcelas do cartão](12-antecipacao.md) aprovada. [PB-13 · Fluxo de caixa e comparação de cenários](13-projecoes.md) aprovada. [PB-24 · Prévia de mesclagem de categorias e fornecedores](24-mesclagem.md) aprovada. [PB-25 · Arquivamento com pendências](25-arquivamento.md) aprovada. [PB-26 · Classificação em lote com pendências](26-classificacao.md) aprovada. [PB-27 · Alterações programadas em recorrências](27-recorrencias.md) aprovada. [PB-28 · Crédito identificado antes da saída](28-transferencias.md) aprovada. [PB-29 · Fechamento de conta com pendências](29-fechamento.md) aprovada. [PB-30 · Projeção de parcelamentos importados em andamento](30-parcelamentos.md) aprovada. [PB-31 · Validação de cotações públicas atípicas](31-cotacoes.md) aprovada. [PB-32 · Revisão de rateios em orçamentos e projetos](32-rateios.md) aprovada. [PB-33 · Cobertura insuficiente de reservas](33-reservas.md) aprovada. [PB-38 · Histórico anterior ao saldo inicial de criptoativos](38-abertura-cripto.md) aprovada. |
| Documents e Intelligence | [PB-14 · Retomada do envio de documentos](14-envios.md) aprovada. [PB-15 · Busca, trechos e abertura de documentos](15-consulta-documental.md) aprovada. [PB-16 · Entrega de respostas do assistente](16-respostas.md) aprovada. [PB-17 · Revisão da configuração inicial](17-configuracao.md) aprovada. [PB-34 · Revisão conjunta de campos documentais](34-revisao-documental.md) aprovada. [PB-35 · Gravação de operações financeiras selecionadas no assistente](35-propostas.md) aprovada. [PB-36 · Exclusão de compras do aprendizado em lote](36-aprendizado.md) aprovada. Fontes autorizadas, propostas confirmadas, guardrails e cotas. |
| Analytics e Automation | [PB-19 · Recuperação de tarefas e notificações](19-reconexao.md) aprovada. [PB-22 · Disponibilidade dos indicadores do dashboard](22-dashboard.md) aprovada. [PB-37 · Leitura de alertas financeiros em vários dispositivos](37-alertas.md) aprovada. |
| Administration | [PB-39 · Ativação conjunta de rotas de IA e cotas](39-ativacao.md) aprovada. [PB-18 · Ferramentas MCP do usuário e da administração](18-ferramentas.md) aprovada. [PB-20 · Protocolos de suporte e sugestões](20-solicitacoes.md) aprovada. [PB-21 · Indicadores e privacidade do feedback de IA](21-feedback.md) aprovada. Configurações e auditoria. |
| Revisão | [Cobertura do catálogo](COVERAGE.md) e [revisão transversal aprovada](REVIEW.md). Na etapa 11, por [entrega planejada](../roadmap/BACKLOG.md), conferir cobertura do [catálogo](../features/INDEX.md), compatibilidade entre clientes e correspondência com o [modelo físico](../data-model/INDEX.md). |

## Critérios por operação

- Identificar domínio, RPC, modalidade, cliente autorizado e finalidade. Especificar campos numerados, tipos, presença, limites, validações, erros seguros e exemplos de resultado. Preservar nomes e números removidos como reservados.
- Documentar autenticação, escopo por recurso, concorrência, repetição, cancelamento e comportamento após reconexão. Distinguir confirmação de recebimento de conclusão do efeito.
- Mapear o dado persistido à tabela responsável, tipo, nulabilidade, chave, restrição, índice e ciclo de vida. Distinguir campos transitórios. Registrar verificações de sucesso, conflito, acesso revogado e recuperação.
- Agrupar decisões que afetem os contratos, a autorização, a retenção, os custos ou a integridade financeira. Registrar os detalhes reversíveis diretamente na especificação.

Esta etapa é documental. Geração de clientes, execução de migrações e testes da aplicação ficam para o desenvolvimento.
