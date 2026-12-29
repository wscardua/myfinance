# ARQ-12 — Revisão de encerramento

**Conjunto aprovado conceitualmente · 3 decisões** · v1.0 · 29/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A aprovação da opção B da ARQ-12.03 conclui a [arquitetura de infraestrutura e operações](ARQ-12-operations.md) e a etapa 4. As 12 arquiteturas orientam a especificação funcional. A implementação da aplicação continua condicionada à conclusão da especificação.

| Questão | Decisão | Evidência ainda necessária |
|---|---|---|
| ARQ-12.01 | [ADR-386 — Uma EC2 com Docker Compose](../adr/ADR-386.md), RDS e S3 privado | Medir carga e custo, ensaiar restauração coordenada e demonstrar RPO de 15 minutos e RTO de 4 horas. A EC2 permanece um ponto único de falha. |
| ARQ-12.02 | [ADR-387 — GitHub Actions com aprovação de produção](../adr/ADR-387.md) | Manter as esteiras locais. Após autorização, validar publicação, monitoramento externo, alertas e reversão no ambiente de destino. |
| ARQ-12.03 | [ADR-388 — Custos e expansão autorizada](../adr/ADR-388.md) | Estimar volumes e custos por serviço, validar orçamento, testar cotas e alertas e medir gargalos antes de ampliar recursos. |

## Continuidade

As [15 lacunas](GAPS.md) permanecem abertas. Para a ARQ-12, acompanhar L02, L10, L12, L13 e L15. Manter o benchmark de embeddings da REV-09 antes do dimensionamento e a sequência preliminar da [REV-11](REVIEW.md). A aprovação conceitual não autoriza provisionamento, despesas, publicação do repositório ou implantação.
