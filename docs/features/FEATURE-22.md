# FEATURE 22 — ASSISTENTE FINANCEIRO PESSOAL

**V1.0 · escopo funcional aprovado** · v1.69 · 31/12/2026 · [Índice](../INDEX.md)

A [UX-04](../ux/04-objetivos.md) inicia a configuração com uma lista sem opções marcadas. Permitir escolher vários objetivos e pedir ajuda sem perder as seleções. A retomada manual independe da IA.

Na [UX-17](../ux/17-esclarecimentos.md), apresentar as contas elegíveis junto à despesa pendente quando houver poucas opções distinguíveis. Aceitar texto livre e adiamento. Não pré-selecionar uma conta nem copiar a escolha de outro item. Atualizar a proposta sem executar o lançamento.

A [UX-40](../ux/40-memorias.md) permite excluir juntos apenas padrões pessoais inferidos do próprio usuário no espaço atual. Exigir seleção explícita e prévia do conjunto. Revalidar todas as fontes e versões antes de confirmar. Uma mudança invalida a revisão inteira. Bloquear novas sugestões somente por escolha explícita nos contextos mostrados. Preservar as ações individuais e as exclusões de compras da [PB-36](../contracts/36-aprendizado.md).

A [UX-18](../ux/18-personalizacao.md) reúne sugestões proativas e aprendizado pessoal no mesmo painel. Mostrar o espaço atual e, para cada controle, estado, efeito e ação independente de pausa ou retomada. Explicar que as atividades abrangidas pela suspensão do aprendizado permanecem excluídas após a retomada.

DIFERENCIAL INTELIGENTE CONFIRMADO.

- A [PB-17](../contracts/17-configuracao.md) exige nova revisão da proposta alterada e das que dependem dela. Preservar escolhas independentes ainda válidas. Se o impacto for incerto, revisar todas as pendências. Aplicar somente as versões atuais confirmadas explicitamente.
- [Configuração inicial adaptativa](../adr/ADR-088.md) opcional, com revisão das sugestões, retomada entre dispositivos e formulários equivalentes sem IA generativa.
- [Retomar a configuração inicial](../adr/ADR-371.md). Permitir alternar entre o assistente opcional e o formulário manual, inclusive sem IA externa. Exigir prévia e confirmação explícita antes de aplicar mudanças financeiras.
- [Exibir o progresso ao retomar a configuração](../adr/ADR-373.md) na própria etapa. Apresentar as etapas pertinentes aos objetivos do usuário, com distinção entre rascunhos e mudanças aplicadas. Manter o resumo disponível no formulário manual sem IA externa.
- [Etapas opcionais puladas](../adr/ADR-374.md). Apresentar “Pulada · opcional” e “Retomar” no resumo. Excluir os rascunhos dessas etapas das alterações a aplicar.
- [Organizar a revisão final por situação](../adr/ADR-381.md). Mostrar “A confirmar”, “Já aplicado” e “Etapas puladas” no assistente e no formulário manual. Identificar a etapa de origem e permitir editar as propostas.
- [Editar propostas na etapa de origem](../adr/ADR-382.md). Abrir o formulário preenchido e retornar automaticamente ao item revisado. Destacar os efeitos da correção e exigir nova prévia e confirmação para mudanças financeiras.
- [Comparar as propostas apenas nos campos corrigidos](../adr/ADR-383.md). Usar “Proposta anterior” e “Proposta atual” e apresentar separadamente a prévia calculada pelo motor financeiro.
- [Comparar com a versão imediatamente anterior](../adr/ADR-384.md). Preservar a comparação se o usuário cancelar a edição ou sair sem alterações.
- [Mostrar uma única vez o resumo de conclusão](../adr/ADR-385.md). Apresentar apenas resultados confirmados pelo servidor, tanto no assistente quanto no formulário manual.
- [Escolher entre retomar o rascunho e começar do zero](../adr/ADR-376.md). Oferecer a escolha também no formulário manual. Recuperar apenas os dados revalidados após a escolha de retomar.
- [Confirmar a substituição do rascunho](../adr/ADR-377.md). Pedir confirmação no assistente e no formulário manual, sem aplicar alterações financeiras.
- [Descartar um rascunho de etapa opcional](../adr/ADR-378.md). Apresentar como ação secundária no assistente e no formulário manual. Explicar a perda da possibilidade de retomada e pedir confirmação.
- [Mostrar o último salvamento confirmado pelo servidor](../adr/ADR-379.md). Exibir a data e a hora no aviso de retomada pelo assistente ou pelo formulário manual, sem revelar valores financeiros.
- [Mostrar o último salvamento no fuso do espaço e identificar o fuso](../adr/ADR-380.md). Aplicar a mesma regra no assistente e no formulário manual. Indicar “horário local” se o espaço ainda estiver sem fuso.
- Para [explicar a próxima etapa](../adr/ADR-228.md), enviar ao provedor autorizado somente o objetivo estruturado, as etapas concluídas pertinentes e a sugestão do servidor. Usar orientação interna se a política impedir o envio ou o provedor estiver indisponível.
- Consultas financeiras.
- [Revelar mensagens individualmente](../adr/ADR-274.md) com a privacidade ativa. Ocultar perguntas, respostas, títulos sensíveis e prévias, inclusive para leitores de tela. Sair da conversa encerra as exibições locais. Mostrar uma resposta não abre documentos nem confirma propostas.
- [Gestão de memórias na conversa](../adr/ADR-098.md), com consulta à origem autorizada das sugestões, correção e exclusão também disponíveis em Minhas Memórias. Ao excluir, oferecer separadamente o [bloqueio de sugestões futuras](../adr/ADR-099.md).
- [Pausa pessoal por workspace](../adr/ADR-104.md) até retomada manual, com indicador visível e acesso à reativação. Preservar pedidos diretos e alertas configurados.
- [No máximo uma sugestão proativa opcional por interação](../adr/ADR-103.md), preservando pedidos explícitos de várias sugestões, esclarecimentos e confirmações.
- [Intervalo por tipo](../adr/ADR-102.md) antes de repetir uma sugestão opcional ignorada pelo mesmo usuário no mesmo workspace e contexto.
- [Sugestão pontual](../adr/ADR-100.md) apenas para o item solicitado explicitamente, com aviso de que o bloqueio permanece ativo.
- O [feedback sobre respostas](../adr/ADR-234.md) permite ao administrador geral avaliar e orientar ajustes. Somente ele acessa a análise administrativa. Sugestões de melhoria e pedidos de suporte têm canais próprios na [área do usuário](FEATURE-30.md).
- A [PB-21](../contracts/21-feedback.md) limita o painel do administrador geral a relatórios predefinidos por período, funcionalidade e versão. Omitir grupos e combinações de resultados que permitam identificar pessoas, inclusive por diferença entre totais.
- [Avaliação por resposta](../adr/ADR-090.md) com 👍 ou 👎, motivo e comentário opcionais, alteração ou retirada do voto e compartilhamento explícito de trechos revisados. Somente o [administrador geral responsável pelo caso](../adr/ADR-224.md) pode ler o trecho na revisão administrativa.
- [Parar de compartilhar](../adr/ADR-225.md) preserva a avaliação. Retirar o voto também encerra o compartilhamento. Um novo voto não concede acesso ao trecho sem nova autorização explícita.
- Ao encerrar o compartilhamento por qualquer dessas ações, [iniciar automaticamente a eliminação da cópia de feedback](../adr/ADR-226.md), preservando a conversa original e o voto quando mantido.
- Informar antes do envio que o [acesso termina ao fechar o caso ou após 30 dias corridos](../adr/ADR-227.md) desde o compartilhamento, o que ocorrer primeiro. Exigir novo compartilhamento explícito para continuar a revisão após esse limite.
- A [PB-16](../contracts/16-respostas.md) permite transmitir blocos independentes após validação no servidor. Aguardar a conferência conjunta quando uma ressalva puder mudar o sentido ou houver dúvida sobre a independência. Revalidar o acesso e a etapa ativa antes de cada envio.
- [Guardrails comuns](../adr/ADR-089.md) para proteger dados, restringir o uso de ferramentas e verificar as respostas.
- [Escolha guiada com texto livre](../adr/ADR-066.md) para esclarecer dados ausentes ou ambíguos. Quando o cartão for omitido, [destacar o preferido sem pré-seleção](../adr/ADR-078.md) entre as opções autorizadas. Preservar campos válidos e permitir correção ou cancelamento antes da confirmação.
- Auxílio ao planejamento.
- Interpretar os indicadores do [resumo periódico](FEATURE-24.md) e sugerir ações com base em dados autorizados. Manter os cálculos no servidor e preservar o resumo determinístico sem IA externa.
- Explicação de indicadores. Na [saúde financeira](FEATURE-27.md), explicar os fatores que influenciaram a nota e sugerir melhorias com base nos dados autorizados. O assistente não atribui pontuações.
- [Total parcial da carteira de criptoativos](../adr/ADR-230.md). Enviar à IA externa apenas os tipos de pendência, sem repetições ou referências por ativo. Exibir os motivos diretamente se a geração estiver indisponível.
- [Variações de gastos por categoria](../adr/ADR-229.md). Enviar à IA externa apenas direção, ordem de contribuição e referências temporárias. Apresentar no servidor nomes autorizados e valores calculados pelo motor financeiro. Preservar a comparação calculada se a geração falhar.
- Comparação de alternativas.
- [Análises extensas em segundo plano](../adr/ADR-082.md) após aceite, com acompanhamento, [cancelamento com confirmação da parada local](../adr/ADR-154.md), aviso de conclusão e consulta posterior dos resultados autorizados. Exibir o [instante de referência](../adr/ADR-083.md) e oferecer nova análise quando houver mudanças relevantes. A [atualização](../adr/ADR-084.md) reaproveita resultados intermediários verificáveis e refaz as etapas afetadas. Após cancelamento, um [novo pedido explícito de leitura](../adr/ADR-155.md) pode aproveitar resultados intermediários válidos e autorizados, com custos separados por execução.
- [Resumo das mudanças entre análises](../adr/ADR-085.md) com pendências novas, resolvidas e mantidas, valores comparáveis e evidências autorizadas.
- [Conferência guiada de comprovantes e lançamentos](../adr/ADR-081.md) com consentimento para investigar e confirmação separada para corrigir.
- [Orientações temporárias de apresentação](../adr/ADR-094.md) por pedido ou, mediante solicitação explícita, pela conversa atual. Permitir consultar e remover a orientação.
- [Preferências pessoais de apresentação](../adr/ADR-095.md) por workspace, com retorno ao padrão global ao remover uma exceção.
- Recomendações personalizadas. A [escolha explícita no pedido atual](../adr/ADR-077.md) prevalece sobre uma preferência salva quando for clara, válida e autorizada.
- Preparação de ações com [prévia versionada e confirmação explícita](../adr/ADR-046.md).
- Conforme a [PB-35](../contracts/35-propostas.md), confirmar a seleção inteira ou deixar todos os itens sem aplicação em caso de falha na transação. Preservar a opção de revisar uma seleção menor em nova prévia.
- [Revisar apenas a proposta selecionada](../adr/ADR-275.md) com a privacidade ativa. Permitir cancelar sem revelar detalhes. Exigir a prévia completa e atual aberta para confirmar e nova confirmação se os efeitos mudarem.
- [Gerar resumos sem ferramentas](../adr/ADR-231.md), inclusive sem chamadas MCP pelo modelo. O servidor prepara os trechos do documento selecionado, valida as referências e indica lacunas.
- [Avisar sobre instruções indevidas dirigidas à IA](../adr/ADR-232.md) quando houver evidência clara, mesmo com resumo completo. Informar que a instrução foi ignorada sem reproduzi-la. Indicar a página apenas quando validada.
- [Sinalizar possível engano](../adr/ADR-233.md) diretamente no aviso, com ou sem voto no resumo. Preservar a avaliação e exigir autorização separada para enviar um trecho.
- Respostas sobre documentos com [referências junto às informações relevantes](../adr/ADR-079.md) e indicação de evidências insuficientes. Apresentar [divergências entre fontes](../adr/ADR-080.md) e esclarecer o dado antes de preparar uma operação que dependa dele.
- [Interface MCP de usuário](../adr/ADR-086.md) limitada ao workspace e aos recursos autorizados, sem efetivação financeira pelo modelo. A [PB-18](../contracts/18-ferramentas.md) separa consulta de saldos, localização de documentos, simulação de compras e preparação de despesas.
- Acesso aos serviços financeiros e documentais por [ferramentas selecionadas a cada etapa](../adr/ADR-064.md), com [validação das entradas e respostas](../adr/ADR-065.md) no servidor.

O assistente deverá estar integrado à experiência do aplicativo. A [orquestração híbrida](../adr/ADR-056.md) permite combinar consultas e simulações autorizadas e informar resultados parciais quando uma etapa falhar.

**[Questão 13 aprovada · 30/12/2026](PENDING.md).** Solicitar esclarecimento para operações ambíguas. Exigir [confirmação explícita das versões selecionadas](../adr/ADR-046.md) das operações independentes. Revalidar permissões e impactos no servidor e preservar a [idempotência por operação](../adr/ADR-044.md).

[Catálogo](INDEX.md)
