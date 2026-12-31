# Backlog por entrega — Opção B

**Sequência e critérios aprovados · execução local por operação** · v1.2 · 31/12/2026 · [Roadmap](INDEX.md)

A [revisão aprovada em 31/12/2026](REVIEW.md) autoriza começar pela [fundação técnica](../development/INDEX.md) no próximo contexto. Cada operação depende da conclusão da própria especificação.

## Primeiro fluxo da V0.1

Executar na ordem abaixo. As referências apontam decisões existentes. Antes de implementar, completar métodos, campos, restrições, recuperação de erro e evidências de teste no [mapa de cobertura](../contracts/COVERAGE.md). A aprovação de 31/12/2026 mantém os quatro itens na [V0.1](V01.md).

| Ordem e operação | Dependências e detalhamento pendente | Critério de aceite aprovado |
|---|---|---|
| 1 · Autenticar, abrir espaço pessoal e administrar acesso | Identity e Administration. UX-23, PB-05, MD-01 a MD-03 e MD-19. Completar ciclo da sessão, papéis e revogação. | Usuário comum não acessa o portal administrativo. Revogar acesso impede reutilizar uma prévia e consultar o recurso por uma sessão anterior. Auditar a ação sem registrar credenciais. |
| 2 · Cadastrar conta e confirmar abertura | Financial. UX-05, UX-38, PB-17, PB-23, MD-04 a MD-06. Especificar criação, seleção da instituição, moeda, data e consulta. | A prévia não muda o saldo. Ao confirmar R$ 1.200,00 de abertura, o saldo passa a R$ 1.200,00 e a receita do período permanece zero. |
| 3 · Registrar despesa manual | Financial. UX-01, PB-01, PB-06 e MD-04. Definir categoria disponível, campos obrigatórios, erros por campo e recuperação do recibo. | Na mesma conta, confirmar R$ 50,00 de despesa paga. Simular perda da resposta e consultar a intenção antes de repetir o envio. Recuperar o recibo com uma única despesa de R$ 50,00. |
| 4 · Consultar e conferir | Financial e Analytics. UX-03, PB-22, MD-05 e MD-17. Distinguir saldo da conta, resultado do período e escopo autorizado. | Sem outros movimentos, reabrir o cliente e observar saldo de R$ 1.150,00 e resultado de −R$ 50,00. Reconstruir o saldo pelo livro. Outra pessoa sem permissão não vê a conta nem seus efeitos nos totais. |

O exemplo deriva da [UX-05](../ux/05-saldo-inicial.md). Aplicar a [ARQ-05](../architecture/ARQ-05-financial.md) ao balanceamento por moeda e à precisão. Conferir teclado, leitor de tela, zoom, temas, estado vazio, falha de rede e retomada em cada cliente aplicável. Preservar o caminho manual sem LLM.

## Distribuição do catálogo e verificações

A coluna FEATURE identifica a versão responsável pela cobertura principal de cada item do [catálogo](../features/INDEX.md). Um recurso parcial pode aparecer antes ou receber complementos depois. Os IDs L remetem às [15 lacunas abertas](../architecture/GAPS.md). A versão indica um ponto de verificação e não comprova encerramento.

| Versão | FEATURE | Evidência de aceite e pendências | Lacunas |
|---|---|---|---|
| V0.1 | 30, 31 | Executar o primeiro fluxo. Rastrear permissões, versões e auditoria. Planejar exportação, desativação e exclusão do espaço. Validar suporte e sugestões com atendimento direto pelo administrador geral. | L03, L04, L07, L08, L09, L14 |
| V0.2 | 01, 02, 03, 04, 05, 06, 29, 32 | Corrigir lançamentos sem perder histórico. Conferir cadastros, transferências próprias, subtotais sem cotação e trânsito de criptoativos contado uma vez. Isolar a coleta administrativa das ferramentas do usuário. | L03, L07, L12 |
| V0.3 | 07, 08, 09 | Uma baixa parcial reduz apenas o residual. Conciliar fatura sem duplicar a despesa. Antes da V0.4, verificar cotas, privacidade, versões dos modelos, custos e indisponibilidade do provedor. | L01, L02, L04, L06, L11, L15 |
| V0.4 | 17, 18, 21 | Reimportar o mesmo arquivo sem duplicar fatos. Permitir correções individuais. Proteger o processamento de conteúdo documental e validar sugestões no servidor. | L01, L05, L06 |
| V0.5 | 19, 28 | Reprocessar por perfil, preservar correções humanas e citar a evidência autorizada. Revogar acesso impede recuperação posterior. Registrar benchmark do BGE-M3 antes de decidir seu uso. | L03, L04, L05, L11 |
| V0.6 | 12, 13, 14, 15, 16 | Testar permissões por plano, mudança de limite, reservas e hipóteses salvas. Simular não altera caixa. Concluir projeto preserva compromissos. | L03, L07 |
| V0.7 | 20, 22, 26 | Rever propostas dependentes na configuração. Bloquear alteração financeira sem confirmação. Verificar guardrails, descarte de memória e avaliação de respostas exclusiva do administrador geral. | L01, L03, L06, L11 |
| V0.8 | 23, 24, 27 | Distinguir histórico insuficiente de valor zero. Documentar condições de disparo e cancelamento. Revogar acesso antes da entrega impede o envio. | L03, L07, L12 |
| V0.9 | — | Testar atualização do desktop, carga, recuperação, portabilidade e exclusão coordenada. Medir custos, RPO e RTO contra a [ARQ-12](../architecture/ARQ-12-review.md). | L02, L09, L10, L12, L13, L14, L15 |
| V1.0 | — | Revisar as 29 funcionalidades, os oito domínios e o estado de cada lacuna. Documentar bloqueios e obter decisão explícita de publicação. | Todas |

## Critério de prontidão

Para cada operação, apontar FEATURE e UX, domínio e contrato público, autorização por espaço e recurso, campos numerados, registros físicos, versões, efeitos, erros, recuperação e cenários de aceite. Conferir as dependências da [revisão de UX](../ux/REVIEW.md) e os [contratos](../contracts/INDEX.md) com o [modelo físico](../data-model/INDEX.md). Manter bloqueada a operação com especificação incompleta.

Na etapa de desenvolvimento, registrar por cenário a versão testada, resultado observado e evidência reproduzível. A validação da documentação não substitui os testes de compatibilidade, isolamento, acessibilidade ou restauração.
