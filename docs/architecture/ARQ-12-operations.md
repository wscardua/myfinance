# ARQ-12 — Infraestrutura e operações

**Em análise · ARQ-12.01 pendente** · v1.0 · 29/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

O proprietário aprovou o [encerramento da ARQ-11](ARQ-11-review.md) e a abertura desta arquitetura em 29/12/2026. A validação prioriza decisões que alterem custos, disponibilidade, proteção de dados ou contratos. Detalhes reversíveis de operação seguem para a especificação.

## Base aprovada

- A [ARQ-01](ARQ-01-solution.md) e o [ADR-005](../adr/ADR-005.md) definem AWS com RDS PostgreSQL, pgvector, S3 privado, IAM e VPC. Manter a estratégia de IA aprovada, incluindo Bedrock e a avaliação do BGE-M3. A V1.0 parte sem alta disponibilidade planejada.
- A [REV-01](REVIEW.md) separa servidor, worker, agendador e serviço de embeddings em processos. O worker atende filas lógicas com [capacidade compartilhada e limites](../adr/ADR-157.md). Distribuir processos entre máquinas preserva os contratos dos oito domínios.
- A [ARQ-04](ARQ-04-data.md) prevê recuperação pontual do banco, versionamento dos objetos e restauração coordenada. O [ADR-217](../adr/ADR-217.md) exige reaplicar exclusões e restrições antes de liberar acessos e automações.

## ARQ-12.01 — Qual estrutura sustenta a operação inicial da V1.0?

**Pendente de aprovação.** Escolher a distribuição dos processos e validar as metas operacionais propostas abaixo. As duas opções mantêm o banco e os documentos fora das máquinas da aplicação.

| Opção | Distribuição com Docker Compose | Custo e risco |
|---|---|---|
| A · Duas EC2 desde o início | Uma para o servidor e o agendador, outra para o worker e os embeddings. | Reduz a disputa por CPU e memória com o servidor. Exige operar duas máquinas e pagar pela capacidade adicional. O servidor continua sem réplica. |
| B · Uma EC2 inicialmente | Quatro processos separados na mesma máquina, com limites para tarefas em segundo plano e capacidade reservada para o atendimento interativo. | Simplifica a operação, mas uma falha da máquina interrompe os quatro processos. Importações e embeddings podem prejudicar consultas. |

### Metas propostas para as duas opções

- **Recuperação.** Em falha de infraestrutura, propor perda máxima de 15 minutos de dados financeiros confirmados (RPO) e até 4 horas desde a interrupção para restabelecer o serviço financeiro essencial (RTO). São metas a medir em ensaio, sem garantia de cumprimento. Se forem inviáveis, rever o custo e o desenho antes da produção.
- **Retomada.** Restaurar em ambiente isolado, conferir registros financeiros e referências aos objetos, reaplicar exclusões e validar permissões. Medir o tempo até liberar o serviço essencial. Manter recursos inconsistentes indisponíveis. Reconstruir índices e indicadores a partir de fontes autorizadas e conferir operações de [resultado incerto](../adr/ADR-149.md) antes de retomar automações.
- **Capacidade e custo.** Medir consultas financeiras durante importações, processamento de documentos e geração de embeddings. Observar latência, espera nas filas, CPU, memória e custo por volume. Comparar o custo mensal total das opções, incluindo banco, armazenamento, backups, tráfego, monitoramento e IA. Região, volume, orçamento e tamanho das máquinas permanecem em aberto. A aprovação conceitual não autoriza contratação nem provisionamento.

### Recomendação para validação

**Opção B com as metas propostas.** Testar a carga mista antes da produção. Separar o processamento pesado se, mesmo com limites por fila, a carga comprometer as metas de atendimento ou provocar falta de memória. Se o problema for disponibilidade do servidor, reavaliar redundância separadamente. Mover o worker para outra máquina não recupera um servidor indisponível.

## Evidências pendentes

| Dependência | Evidência a produzir |
|---|---|
| [L02 e L13](GAPS.md) · recursos e carga | Comparação de carga mista, consumo e latência, incluindo o benchmark da [REV-09](REVIEW.md) antes do dimensionamento. |
| [L10](GAPS.md) · distribuição | Validar publicação gradual, retirada e recuperação de versões do [desktop](ARQ-11-clients.md). |
| [L12](GAPS.md) · falhas externas | Exercitar [pausa e retomada gradual](../adr/ADR-150.md), acesso sem IA externa e prevenção de duplicidades. |
| [L15](GAPS.md) · orçamento | Estimar custo por cenário de volume e definir limites de consumo e alertas com orçamento validado. |

Os ensaios, preços e resultados de dimensionamento permanecem pendentes. A implementação aguarda a conclusão da arquitetura e da especificação.
