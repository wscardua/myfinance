# ARQ-12 — Infraestrutura e operações

**Aprovada conceitualmente · 3 de 3** · v1.5 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

O proprietário aprovou o [encerramento da ARQ-11](ARQ-11-review.md) e a abertura desta arquitetura em 29/12/2026. A validação prioriza decisões que alterem custos, disponibilidade, proteção de dados ou contratos. Detalhes reversíveis de operação seguem para a especificação.

## Base aprovada

- A [ARQ-01](ARQ-01-solution.md) e o [ADR-005](../adr/ADR-005.md) definem AWS com RDS PostgreSQL, pgvector, S3 privado, IAM e VPC. Manter a estratégia de IA aprovada, incluindo Bedrock e a avaliação do BGE-M3. A V1.0 parte sem alta disponibilidade planejada.
- A [REV-01](REVIEW.md) separa servidor, worker, agendador e serviço de embeddings em processos. O worker atende filas lógicas com [capacidade compartilhada e limites](../adr/ADR-157.md). Distribuir processos entre máquinas preserva os contratos dos oito domínios.
- A [ARQ-04](ARQ-04-data.md) prevê recuperação pontual do banco, versionamento dos objetos e restauração coordenada. O [ADR-217](../adr/ADR-217.md) exige reaplicar exclusões e restrições antes de liberar acessos e automações.

## ARQ-12.01 — Qual estrutura sustenta a operação inicial da V1.0?

As duas opções mantêm o banco e os documentos fora das máquinas da aplicação.

| Opção | Distribuição com Docker Compose | Custo e risco |
|---|---|---|
| A · Duas EC2 desde o início | Uma para o servidor e o agendador, outra para o worker e os embeddings. | Reduz a disputa por CPU e memória com o servidor. Exige operar duas máquinas e pagar pela capacidade adicional. O servidor continua sem réplica. |
| B · Uma EC2 inicialmente | Quatro processos separados na mesma máquina, com limites para tarefas em segundo plano e capacidade reservada para o atendimento interativo. | Simplifica a operação, mas uma falha da máquina interrompe os quatro processos. Importações e embeddings podem prejudicar consultas. |

### Metas aprovadas e validação

- **Recuperação.** Adotar backups automatizados e recuperação pontual. Em falha de infraestrutura, admitir perda máxima de 15 minutos de dados financeiros confirmados (RPO) e até 4 horas desde a interrupção para restabelecer o serviço financeiro essencial (RTO). São metas a medir em ensaio, sem garantia de cumprimento. Se forem inviáveis, rever o custo e o desenho antes da produção.
- **Cobertura.** A [UX-28](../ux/28-recuperacao.md) estabelece uma janela móvel de 30 dias para recuperação coordenada do banco e dos documentos. A expiração depende da verificação das cópias e restaurações em curso. Reaplicar exclusões e restrições antes de liberar acessos ou automações. Medir custo e testar a restauração do ponto mais antigo anunciado.
- **Retomada.** Restaurar em ambiente isolado, conferir registros financeiros e referências aos objetos, reaplicar exclusões e validar permissões. Medir o tempo até liberar o serviço essencial. Manter recursos inconsistentes indisponíveis. Reconstruir índices e indicadores a partir de fontes autorizadas e conferir operações de [resultado incerto](../adr/ADR-149.md) antes de retomar automações.
- **Capacidade e custo.** Medir consultas financeiras durante importações, processamento de documentos e geração de embeddings. Observar latência, espera nas filas, CPU, memória e custo por volume. Comparar o custo mensal total das opções, incluindo banco, armazenamento, backups, tráfego, monitoramento e IA. Região, volume, orçamento e tamanho das máquinas permanecem em aberto. A aprovação conceitual não autoriza contratação nem provisionamento.

### Decisão aprovada · [ADR-386](../adr/ADR-386.md)

**Opção B.** Iniciar com uma EC2, Docker Compose e limites de recursos para os quatro processos. Testar a carga mista antes da produção. Separar o processamento pesado se, mesmo com limites por fila, a carga comprometer as metas de atendimento ou provocar falta de memória. Se o problema for disponibilidade do servidor, reavaliar redundância separadamente. Mover o worker para outra máquina não recupera um servidor indisponível.

## ARQ-12.02 — Como publicar versões e acompanhar a operação?

Escolher o fluxo de atualização do servidor e do portal na infraestrutura inicial. Manter as regras próprias de [distribuição do desktop](ARQ-11-clients.md).

| Opção | Fluxo | Consequência |
|---|---|---|
| A · Publicação manual | Após os testes automatizados, o responsável executa um roteiro de publicação, verificação e recuperação. | Menor esforço inicial de automação, maior dependência da execução manual durante falhas. |
| B · Publicação automatizada com aprovação | Automatizar testes, empacotamento, implantação e verificações. O responsável autoriza a entrada em produção. | Exige preparar e manter a automação, mas torna as publicações repetíveis e reduz o trabalho manual. |

### Decisão aprovada · [ADR-387](../adr/ADR-387.md)

**Opção B.** Usar GitHub Actions no repositório do projeto com aprovação manual de produção. Manter a [estrutura de CI/CD](../../ci/README.md) local até autorização para publicar. Adotar o fluxo abaixo sem exigir uma segunda máquina permanente ou uma equipe de revisão.

- **Publicação.** Testar a versão e as [migrações](ARQ-04-data.md) em ambiente isolado. Promover o mesmo artefato versionado após autorização. Avisar sobre a janela de manutenção quando houver interrupção prevista na EC2 única.
- **Falhas.** Verificar o serviço, as filas e as operações essenciais após publicar. Suspender a implantação em caso de falha. Voltar à versão anterior da aplicação apenas se compatível com os dados e contratos atuais. Caso contrário, manter a operação afetada suspensa e aplicar uma correção validada. Evitar restaurar o banco automaticamente a cada falha de versão.
- **Monitoramento.** Alertar o administrador geral sobre indisponibilidade, erros, saturação, filas paradas e falhas de backup. Detectar a queda da EC2 por uma verificação externa à máquina. Usar registros operacionais sem conteúdo financeiro privado ou credenciais. Incluir custos de automação, monitoramento e retenção na estimativa operacional.
- **Manutenção.** Planejar atualizações de sistema e dependências, ensaiar reversão e recuperação, e conferir resultados incertos antes de reativar tarefas. Detalhar periodicidade, ferramentas e procedimentos na especificação.

## ARQ-12.03 — Custos, escalabilidade e governança operacional

Como controlar despesas e decidir quando ampliar a infraestrutura?

| Opção | Critério | Risco |
|---|---|---|
| A · Revisão periódica | Revisar mensalmente consumo e capacidade e ajustar manualmente. | Picos podem passar despercebidos até a revisão. |
| B · Alertas e expansão autorizada | Acompanhar consumo e projeção por serviço, alertar o administrador e exigir aprovação para ampliar a capacidade contratada. | Exige configurar limites e acompanhar alertas. |

### Decisão aprovada · [ADR-388](../adr/ADR-388.md)

**Opção B.** Monitorar continuamente consumo e projeções por serviço, com alertas progressivos ao administrador geral. Exigir evidência de gargalo e aprovação explícita para ampliar a capacidade contratada. Incluir infraestrutura, IA, CI/CD, tráfego e armazenamento no orçamento. A [RN-05.01](../business-rules/05-administracao-governanca.md) exige margem simultânea nas cotas diárias e mensais de IA por usuário, finalidade e workspace. Renovar pelos dias e meses civis em UTC, sem acumular sobras. Reduzir tarefas opcionais sob pressão, preservando operações financeiras essenciais e backups. Rever capacidade com base em latência, memória e filas persistentes após otimização. Fixar valores após estimativas de volume e testes, antes da contratação.

## Evidências pendentes

| Dependência | Evidência a produzir |
|---|---|
| [L02 e L13](GAPS.md) · recursos e carga | Comparação de carga mista, consumo e latência, incluindo o benchmark da [REV-09](REVIEW.md) antes do dimensionamento. |
| [L10](GAPS.md) · distribuição | Validar publicação gradual, retirada e recuperação de versões do [desktop](ARQ-11-clients.md). |
| [L12](GAPS.md) · falhas externas | Exercitar [pausa e retomada gradual](../adr/ADR-150.md), acesso sem IA externa e prevenção de duplicidades. |
| [L15](GAPS.md) · orçamento | Estimar custo por cenário de volume e definir limites de consumo e alertas com orçamento validado. |

Os ensaios, preços e resultados de dimensionamento permanecem pendentes. A [revisão de encerramento](ARQ-12-review.md) conclui a etapa arquitetural. A implementação da aplicação aguarda a conclusão da especificação.
