# ARQ-06 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 35 decisões** · v1.8 · 27/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [arquitetura de IA](ARQ-06-ai.md) mantém a orquestração no backend modular. O assistente interpreta pedidos e apresenta evidências. Os domínios validam as operações pelos contratos públicos. Os cálculos financeiros ficam no motor e as alterações propostas exigem prévia e confirmação explícita.

## Decisões por questão

| Questão | Decisão aprovada |
|---|---|
| ARQ-06.01 | [ADR-056 — Orquestração híbrida de pedidos de IA](../adr/ADR-056.md) |
| ARQ-06.02 | [ADR-057 — Roteamento de modelos generativos por tarefa](../adr/ADR-057.md) |
| ARQ-06.03 | [ADR-058 — Avaliação de modelos com casos versionados por tarefa](../adr/ADR-058.md) |
| ARQ-06.04 | [ADR-059 — Critérios mínimos independentes por tarefa](../adr/ADR-059.md) |
| ARQ-06.05 | [ADR-060 — Ativação administrativa de rotas de IA por tarefa e ambiente](../adr/ADR-060.md) |
| ARQ-06.06 | [ADR-061 — Reserva prévia do orçamento de inferência por tentativa](../adr/ADR-061.md) |
| ARQ-06.07 | [ADR-062 — Conciliação automática do consumo de IA com revisão de exceções](../adr/ADR-062.md) |
| ARQ-06.08 | [ADR-063 — Limites de execução de IA por tarefa](../adr/ADR-063.md) |
| ARQ-06.09 | [ADR-064 — Catálogo de ferramentas de IA com seleção por etapa](../adr/ADR-064.md) |
| ARQ-06.10 | [ADR-065 — Validação comum dos contratos de ferramentas e regras por domínio](../adr/ADR-065.md) |
| ARQ-06.11 | [ADR-066 — Esclarecimento guiado de pedidos ambíguos](../adr/ADR-066.md) |
| ARQ-06.12 | [ADR-067 — Matriz de privacidade por tarefa, ferramenta e provedor](../adr/ADR-067.md) |
| ARQ-06.13 | [ADR-068 — Referências temporárias por pedido](../adr/ADR-068.md) |
| ARQ-06.14 | [ADR-069 — Continuidade manual de pedidos incompletos](../adr/ADR-069.md) |
| ARQ-06.15 | [ADR-070 — Descarte de respostas tardias após a transição manual](../adr/ADR-070.md) |
| ARQ-06.16 | [ADR-071 — Exceções por tarefa para modelos sem revisão identificável](../adr/ADR-071.md) |
| ARQ-06.17 | [ADR-072 — Expiração automática das exceções de revisão de modelo](../adr/ADR-072.md) |
| ARQ-06.18 | [ADR-073 — Avaliação inicial no Amazon Bedrock e expansão por necessidade](../adr/ADR-073.md) |
| ARQ-06.19 | [ADR-074 — Triagem e avaliação completa de modelos por tarefa](../adr/ADR-074.md) |
| ARQ-06.20 | [ADR-075 — Casos reservados para validação final](../adr/ADR-075.md) |
| ARQ-06.21 | [ADR-076 — Repetições por risco na avaliação de estabilidade](../adr/ADR-076.md) |
| ARQ-06.22 | [ADR-077 — Prioridade da escolha explícita no pedido atual](../adr/ADR-077.md) |
| ARQ-06.23 | [ADR-078 — Destaque do cartão preferido sem pré-seleção](../adr/ADR-078.md) |
| ARQ-06.24 | [ADR-079 — Referências junto às afirmações documentais](../adr/ADR-079.md) |
| ARQ-06.25 | [ADR-080 — Apresentação de divergências entre fontes documentais](../adr/ADR-080.md) |
| ARQ-06.26 | [ADR-081 — Conferência guiada de comprovantes e lançamentos](../adr/ADR-081.md) |
| ARQ-06.27 | [ADR-082 — Análises extensas do assistente em segundo plano](../adr/ADR-082.md) |
| ARQ-06.28 | [ADR-083 — Instante de referência das análises em segundo plano](../adr/ADR-083.md) |
| ARQ-06.29 | [ADR-084 — Reaproveitamento seletivo na atualização de análises](../adr/ADR-084.md) |
| ARQ-06.30 | [ADR-085 — Resumo das mudanças entre análises](../adr/ADR-085.md) |
| ARQ-06.31 | [ADR-086 — Interfaces MCP segregadas para administração e usuários](../adr/ADR-086.md) |
| ARQ-06.32 | [ADR-087 — Cotações diárias de moedas e criptoativos](../adr/ADR-087.md) |
| ARQ-06.33 | [ADR-088 — Configuração inicial adaptativa do espaço pessoal](../adr/ADR-088.md) |
| ARQ-06.34 | [ADR-089 — Guardrails comuns e versionados por finalidade](../adr/ADR-089.md) |
| ARQ-06.35 | [ADR-090 — Avaliação estruturada das respostas do assistente](../adr/ADR-090.md) |

## Ampliação solicitada em 27/12/2026

As cinco decisões adicionais foram aprovadas nos ADRs 086 a 090. A V1.0 inclui os preços automáticos de referência para criptoativos conforme a revisão do [ADR-054](../adr/ADR-054.md). A carteira permanece sem custódia.

Verificar a separação das interfaces MCP, a prioridade das cotações manuais válidas e a retomada da configuração sem duplicação. Testar os guardrails com documentos legítimos e instruções indevidas. Conferir alteração e retirada de votos, proteção de comentários e ausência de efeitos financeiros ou mudanças automáticas de política. As ARQ-10.51 a 10.54 detalharam acesso, retenção e exclusão do trecho. A [ARQ-10.61](../adr/ADR-234.md) reservou a análise de feedback ao administrador geral.

## Pontos a verificar antes do uso em produção

As [lacunas](GAPS.md) continuam abertas. A [revisão transversal](REVIEW.md) orienta as verificações.

| ID | Evidência necessária |
|---|---|
| L01 | Verificar consultas determinísticas e continuidade manual sem IA generativa. |
| L04 | Rastrear os dados, perfis e configurações utilizados. Comparar atualizações seletivas com execuções integrais e testar mudanças de acesso entre relatórios. |
| L06 | Detalhar a matriz de privacidade e verificar o conteúdo enviado a cada provedor, inclusive nas rotas alternativas. |
| L11 | Identificar a revisão do modelo por tentativa e verificar vigência, expiração e renovação das exceções. |

O [plano de avaliação](../adr/ADR-073.md) começa pelo Amazon Bedrock. A seleção de modelos generativos depende da verificação de disponibilidade, preços e limites e dos benchmarks por tarefa. O BGE-M3 permanece escolhido para embeddings locais, com medições pendentes. Nenhum resultado de desempenho ou economia foi demonstrado por esta revisão.

## Alcance da aprovação

O proprietário aprovou o encerramento conceitual das 35 decisões em 27/12/2026. A [estratégia de IA](../ai/STRATEGY.md) ainda distingue componentes aprovados e propostos. A gestão de memórias fica para a ARQ-07, os perfis documentais para a ARQ-08, o processamento assíncrono para a ARQ-09 e os controles de segurança para a ARQ-10. A apresentação nos clientes e o dimensionamento de infraestrutura permanecem nas ARQ-11 e ARQ-12.

A [ARQ-07](ARQ-07-memory.md) foi aberta para análise. A implementação aguarda a conclusão da arquitetura e da especificação.
