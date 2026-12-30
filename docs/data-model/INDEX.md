# Etapa 7 — Modelagem física dos dados

**MD-01 a MD-20 aprovadas · encerramento aprovado** · v1.21 · 30/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

Em 30/12/2026, o proprietário aprovou a [revisão da etapa 6](../business-rules/REVIEW.md). A etapa 7 transforma as regras em especificações físicas do PostgreSQL. A [ARQ-04](../architecture/ARQ-04-data.md) e a [revisão de arquitetura](../architecture/REVIEW.md) permanecem vigentes. Exemplos e propostas permanecem preliminares até a aprovação da decisão correspondente.

## Sequência de trabalho proposta

| Frente | Cobertura | Estado |
|---|---|---|
| Convenções comuns | [MD-01 · Chaves e integridade por workspace](01-chaves.md), [MD-06 · Precisão decimal na persistência](06-precisao.md) | MD-01 e MD-06 aprovadas |
| Identidade e acesso | [MD-02 · Vínculos e acesso a recursos restritos](02-acesso.md). [MD-03 · Papéis por escopo e sessões](03-papeis-sessoes.md) | MD-02 e MD-03 aprovadas |
| Núcleo financeiro | [MD-04 · Integridade dos lançamentos financeiros](04-lancamentos.md). [MD-05 · Contas financeiras, contas contábeis e saldos](05-contas.md). [MD-07 · Posições de criptoativos por carteira](07-criptoativos.md). [MD-08 · Cotações públicas e privadas](08-cotacoes.md). [MD-09 · Contas a pagar e a receber](09-compromissos.md). [MD-10 · Cartões, parcelas e revisões de faturas](10-faturas.md) | MD-04, MD-05 e MD-07 a MD-10 aprovadas |
| Planejamento | [MD-11 · Histórico de simulações salvas](11-simulacoes.md). [MD-12 · Orçamentos, projetos e metas](12-planejamento.md) | MD-11 e MD-12 aprovadas |
| Documentos | [MD-13 · Metadados por tipo de documento](13-metadados.md). [MD-14 · Trechos e vetores entre gerações de busca](14-geracoes.md) | MD-13 e MD-14 aprovadas |
| Inteligência | [MD-15 · Memórias da IA e suas fontes](15-memorias.md). [MD-16 · Consumo e saldo das cotas de IA](16-consumo-ia.md) | MD-15 e MD-16 aprovadas |
| Análises | [MD-17 · Indicadores e agregações do dashboard](17-indicadores.md) | MD-17 aprovada |
| Execução | [MD-18 · Filas e histórico de execução](18-filas.md) | MD-18 aprovada |
| Administração e revisão transversal | [MD-19 · Auditoria e retenção](19-auditoria.md). [MD-20 · Configurações administrativas e cotas](20-configuracoes.md). [Revisão dos oito domínios](REVIEW.md) | MD-19 e MD-20 aprovadas. Encerramento aprovado |

Para cada tabela candidata, registrar finalidade, domínio responsável, escopo, colunas, tipos, nulabilidade, chaves, restrições e índices justificados por consultas. Relacionar permissões de leitura e escrita, ciclo de vida, referências às decisões e casos de verificação. Manter os contratos públicos da [ARQ-02](../architecture/ARQ-02-backend.md) e evitar duplicar a fonte de verdade.

A etapa é documental. A execução de migrações, a publicação das esteiras e a contratação de infraestrutura permanecem fora desta abertura.

Em 30/12/2026, o proprietário aprovou a opção B da revisão. Completar o dicionário por operação na [etapa 8](../contracts/INDEX.md).
