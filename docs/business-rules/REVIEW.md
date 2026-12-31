# Etapa 6 — Revisão das regras de negócio

**Nove decisões aprovadas · encerramento aprovado** · v1.1 · 30/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

Os [cinco blocos](INDEX.md) preservam as [17 decisões da etapa 5](../features/PENDING.md), o [catálogo de 32 funcionalidades](../features/INDEX.md) e os contratos dos oito domínios da [arquitetura revisada](../architecture/REVIEW.md). O escopo permanece em 29 funcionalidades na V1.0 e três adiadas.

| Bloco | Decisões aprovadas | Critério para a especificação |
|---|---|---|
| [Núcleo financeiro](01-nucleo-financeiro.md) | RN-01.01, RN-01.02 e RN-01.03 | Preservar a identidade das recorrências, transportar o custo por conta e moeda e limitar o uso de cotações defasadas à avaliação patrimonial. |
| [Planejamento](02-planejamento.md) | RN-02.01 e RN-02.02 | Projetar apenas o residual em aberto e substituir estimativas históricas pelo compromisso confirmado, sem alterar o realizado. |
| [Inteligência artificial](03-inteligencia-artificial.md) | RN-03.01 e RN-03.02 | Calcular as seis dimensões pelos três meses completos anteriores. Exigir 80% de cobertura e as três dimensões obrigatórias. A IA pode explicar a nota calculada pelo motor financeiro. |
| [Documentos e automações](04-documentos-automacoes.md) | RN-04.01 | Avaliar diariamente os próximos 30 dias. Distinguir o aviso principal do preventivo opcional, sem repetir o mesmo nível enquanto persistir o risco. |
| [Administração e governança](05-administracao-governanca.md) | RN-05.01 | Reservar simultaneamente nas cotas diária e mensal. Renovar em UTC e conciliar a tentativa nos períodos de origem. |

## Pontos que permanecem abertos

- Os valores das cotas e as faixas de alerta dependem de volumes, preços e medições conforme [L15](../architecture/GAPS.md). As reservas são estimativas e a cobrança final pode divergir. As 15 lacunas técnicas continuam sujeitas a verificação.
- Os parâmetros do índice são critérios de produto sem validação empírica. A [FEATURE 10](../features/FEATURE-10.md) segue adiada. Quando faltar informação sobre dívida, usar a regra de cobertura sem presumir saldo zero.
- Manter [MFA como melhoria futura](../adr/ADR-192.md), [atendimento direto pelo administrador geral](../adr/ADR-345.md) e [análise de feedback restrita](../adr/ADR-234.md). Preservar a autorização por recurso em consultas, automações e resultados derivados.

## Encerramento aprovado · 30/12/2026

O proprietário aprovou o encerramento da etapa 6 e a abertura da [etapa 7 de modelagem física dos dados](../data-model/INDEX.md). A [ARQ-04](../architecture/ARQ-04-data.md) orienta a definição de tabelas, chaves, restrições, isolamento por workspace e índices por domínio. As esteiras permanecem locais e a implementação da aplicação aguarda a conclusão da especificação.
