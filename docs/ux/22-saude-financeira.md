# UX-22 — Detalhes da saúde financeira

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Ao abrir a [saúde financeira](../features/FEATURE-27.md) pelo dashboard, qual informação deve acompanhar a nota primeiro? As duas opções mantêm período, cobertura, limitações, versão do método e acesso aos critérios.

| Opção | Abertura | Benefício e risco |
|---|---|---|
| A · Evolução primeiro | Apresentar as avaliações mensais comparáveis e oferecer a composição. | Facilita acompanhar mudanças. Pode haver pouco histórico para novos usuários. |
| B · Composição primeiro | Mostrar as seis dimensões com notas, pesos e lacunas e oferecer a evolução. | Explica o resultado mesmo na primeira avaliação. A tendência exige abrir o histórico. |

![Histórico e composição do índice informativo de saúde financeira](22-saude-financeira.png)

**Opção B aprovada em 31/12/2026.** Na [figura](22-saude-financeira.svg), a nota atual segue o exemplo da [RN-03.01](../business-rules/03-inteligencia-artificial.md). O endividamento sem dados fica fora do cálculo. As cinco dimensões válidas somam 90% do peso e incluem as três obrigatórias. O histórico é fictício. O índice tem finalidade informativa e não se destina à avaliação de crédito.

## Fluxo e contrato aprovados

- Usar a [PB-22](../contracts/22-dashboard.md) com uma consulta de Analytics por espaço, período e referência autorizada. Retornar as dimensões, notas disponíveis, pesos, contribuições, limitações e histórico com versão, composição e comparabilidade. Manter o cálculo determinístico em Financial, disponível sem IA externa.
- Apresentar o período de três meses completos conforme a RN-03.02. Quando faltar uma dimensão obrigatória ou a cobertura for inferior a 80%, explicar a ausência da nota geral e preservar os indicadores disponíveis. Distinguir dado ausente, zero observado e falha de consulta.
- Permitir consultar a contribuição de cada dimensão e a evolução em tabela acessível. Não comparar períodos de métodos, composições ou escopos incompatíveis. Separar hipóteses de [simulação](../data-model/11-simulacoes.md) dos resultados observados.
- Conferir cobertura de 90% sem endividamento, 85% sem regularidade, ausência de histórico, troca de espaço, privacidade e perda de acesso às fontes.

**Histórico · 31/12/2026.** Aprovada a composição como tela inicial. O histórico permanece acessível sem IA externa. A escolha preserva as regras de cálculo e elegibilidade.
