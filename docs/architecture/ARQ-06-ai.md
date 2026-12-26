# ARQ-06 — Arquitetura de inteligência artificial

**Em análise · ARQ-06.01 pendente** · v1.0 · 26/12/2026 · [Índice](../INDEX.md)

## Ponto de partida aprovado

A [ARQ-05](ARQ-05-review.md) foi aprovada conceitualmente. A aplicação controla a orquestração e o acesso aos dados. O domínio Intelligence interpreta e coordena chamadas aos contratos públicos dos oito domínios, respeitando as [REV-03 a REV-08](REVIEW.md). O LLM não acessa diretamente o banco, calcula valores financeiros ou executa alterações.

Financial calcula saldos e efeitos financeiros. Planning calcula projeções e simulações. Analytics fornece indicadores. Identity participa da autorização. Documents fornece conteúdo autorizado conforme os [perfis documentais](../ai/PROFILES.md). Automation agenda tarefas e entrega notificações. Administration mantém configurações e governança. A autorização do workspace e de cada recurso se aplica também a dados derivados, memórias, documentos e workers.

O [ADR-046](../adr/ADR-046.md) exige prévia versionada e confirmação explícita para mudanças financeiras sugeridas. O servidor revalida permissões e impactos, pede nova confirmação se os efeitos mudarem e aplica [idempotência](../adr/ADR-044.md). As operações determinísticas permanecem disponíveis sem o LLM externo.

## ARQ-06.01 — Como coordenar pedidos simples e compostos?

**Pendente de aprovação.** O [assistente financeiro](../features/FEATURE-22.md) deve responder a consultas objetivas e ajudar o usuário a comparar alternativas. A escolha define como a aplicação seleciona as etapas de cada pedido.

| Opção | Coordenação | Consequências |
|---|---|---|
| A · Fluxos predefinidos | O servidor seleciona uma sequência previamente especificada para cada intenção. O modelo pode interpretar o pedido e explicar a resposta. | Facilita prever custo e testar cada sequência. Pedidos que combinam intenções exigem novos fluxos ou interação em etapas. |
| B · Orquestração híbrida | Manter fluxos predefinidos para tarefas conhecidas. Para pedidos compostos, permitir que o modelo proponha uma sequência limitada de consultas e simulações autorizadas. | Atende combinações novas. Pode aumentar a latência e o consumo de tokens e exige validação de cada etapa. |

### Recomendação para validação

**Opção B.** Começar pelos fluxos mais frequentes dentro de Intelligence no [backend modular](ARQ-02-backend.md). Usar regras determinísticas ou aprendidas quando suficientes. Recorrer ao modelo apenas quando a interpretação ou a combinação de etapas justificar o custo. A proposta não requer outro serviço nem um agente autônomo por domínio.

O servidor delimita ferramentas, valida parâmetros e permissões em cada chamada e limita tempo, etapas, contexto e tokens. Se faltar informação essencial, solicita esclarecimento. Se uma etapa falhar ou o orçamento de execução acabar, informa o que foi possível verificar e quais resultados ficaram pendentes. Nenhuma etapa de consulta pode efetivar uma mudança financeira.

### Exemplo de verificação proposto

Diante de “Quanto tenho livre até sexta e como muda minha projeção se eu reservar R$ 500 para a viagem?”, o servidor identifica a data de corte e o projeto autorizado. Financial calcula o [saldo livre](../adr/ADR-041.md). Planning simula o cenário considerando os vínculos já existentes. O assistente compara os resultados sem constituir a reserva. Se o usuário quiser efetivá-la, iniciar o fluxo de prévia e confirmação. Se a simulação falhar, exibir apenas o saldo apurado e identificar a comparação pendente.

## Pauta proposta para as próximas decisões

- Provedores, seleção de modelos por tarefa, limites de uso, custo e latência.
- Contratos de ferramentas, tratamento de ambiguidades, dados mínimos por finalidade e proteção de informações privadas.
- Continuidade sem serviços generativos, rastreabilidade, avaliação da qualidade e controle de versões.
- Fronteiras com memória e personalização (ARQ-07), recuperação documental (ARQ-08), processamento assíncrono (ARQ-09) e segurança (ARQ-10).

A [estratégia preliminar](../ai/STRATEGY.md) mantém Amazon Bedrock como candidato prioritário e BGE-M3 como escolha para embeddings locais no servidor, com benchmark pendente. Nenhum modelo generativo, preço ou limite numérico foi aprovado nesta abertura.

## Lacunas e evidências propostas

As [lacunas](GAPS.md) permanecem abertas. A aprovação conceitual não substitui a verificação no produto.

| ID | Evidência esperada |
|---|---|
| L01 | Verificar o comportamento das funções determinísticas com o LLM indisponível. |
| L04 | Rastrear versões efetivas de configurações e perfis por execução, em conjunto com a ARQ-08. |
| L06 | Documentar quais dados cada funcionalidade pode enviar a cada provedor, em conjunto com a ARQ-10. |
| L11 | Registrar o modelo e a revisão utilizados em cada execução, explicitando limitações de identificação. |
