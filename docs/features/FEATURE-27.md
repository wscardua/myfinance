# FEATURE 27 — INDICADOR DE SAÚDE FINANCEIRA

**V1.0 · escopo funcional aprovado** · v1.9 · 31/12/2026 · [Índice](../INDEX.md)

Na [UX-22](../ux/22-saude-financeira.md), abrir os detalhes pela composição das seis dimensões, com período, método, notas, pesos, contribuições e lacunas. Manter acesso aos critérios e à evolução em tabela acessível, separando períodos não comparáveis. A apresentação independe da IA.

DIFERENCIAL INTELIGENTE CONFIRMADO.

- Equilíbrio entre receitas e despesas.
- Capacidade de poupança.
- Comprometimento de renda.
- Reservas.
- Regularidade de pagamentos.
- Indicadores de endividamento conforme dados disponíveis.
- Evolução histórica.
- A [PB-22](../contracts/22-dashboard.md) distingue nota válida igual a zero, cobertura insuficiente e falha de consulta. Preservar os indicadores independentes quando a nota geral estiver indisponível.
- Explicação transparente dos critérios.
- Recomendações de melhoria.

## [Questão 14 aprovada · 30/12/2026](PENDING.md)

Exibir no [dashboard](FEATURE-01.md) um índice informativo de 0 a 100 junto aos indicadores individuais. Explicar os critérios, a contribuição de cada dimensão e os fatores que reduziram a pontuação. Apresentar a evolução histórica com o período de referência e a versão do método. O índice não se destina à avaliação de crédito.

O motor financeiro calcula a pontuação por regras determinísticas. Analytics fornece os indicadores e a série histórica. Revalidar no servidor o acesso ao workspace, às fontes e aos resultados derivados. Quando os dados autorizados forem insuficientes, explicar a limitação e apresentar somente os indicadores válidos. Ausência de dados não equivale a nota zero.

O [assistente](FEATURE-22.md) explica resultados e oferece recomendações personalizadas, sem atribuir notas. Manter o índice acessível sem IA externa. Permitir [simular melhorias](FEATURE-16.md) sem alterar fatos financeiros ou substituir a série observada.

No [resumo periódico](FEATURE-24.md), apresentar a variação do índice apenas quando houver dados autorizados suficientes e resultados comparáveis.

**[RN-03.01 aprovada · 30/12/2026](../business-rules/03-inteligencia-artificial.md).** Calcular a média ponderada das notas válidas com pelo menos 80% do peso total. Exigir equilíbrio, comprometimento da renda e regularidade dos pagamentos. Exibir a cobertura e limitar comparações a períodos equivalentes com a mesma versão, composição e escopo autorizado. [Versionar o método e respeitar permissões](../architecture/REVIEW.md) conforme REV-03, REV-04 e REV-07.

**[RN-03.02 aprovada · 30/12/2026](../business-rules/03-inteligencia-artificial.md).** Atualizar mensalmente as seis dimensões usando os três últimos meses completos do workspace. Limitar cada nota válida a 0–100 antes da ponderação. Sem obrigações com vencimento na janela, a regularidade e a nota geral ficam indisponíveis. Preservar os demais indicadores válidos.

A [MD-11](../data-model/11-simulacoes.md) preserva o resultado simulado por versão. Sinalizar diferenças de método ou cobertura que impeçam comparar as notas.

[Catálogo](INDEX.md)
