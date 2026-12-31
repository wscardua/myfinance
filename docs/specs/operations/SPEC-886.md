# SPEC-886 — Recuperação, publicação e orçamento

```yaml
{
  "id": "SPEC-886",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-386.md",
    "docs/architecture/ARQ-12-operations.md",
    "docs/adr/ADR-387.md",
    "docs/adr/ADR-388.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations",
    "performance"
  ],
  "tarefas": {
    "TASK-0886": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-386",
    "ADR-387",
    "ADR-388"
  ],
  "requisitos": {
    "FR-001": "ADR-386 · Iniciar a V1.0 na AWS com uma EC2 e quatro processos separados pelo Docker Compose. Manter servidor, worker, agendador e serviço de embeddings conforme a REV-01. Limitar tarefas pesadas por fila e reservar capacidade para consultas e operações interativas. Manter PostgreSQL e pgvector no RDS e documentos no S3 privado.",
    "FR-002": "ADR-387 · Usar o repositório GitHub do orgfin4u e GitHub Actions para automatizar testes, empacotamento, implantação e verificações do servidor e do portal. Exigir aprovação manual para produção. Manter a distribuição do desktop separada. O proprietário orientou manter os arquivos locais por enquanto.",
    "FR-003": "ADR-388 · Acompanhar continuamente consumo e projeção de gastos por serviço, incluindo infraestrutura AWS, IA, armazenamento, tráfego e CI/CD. Alertar progressivamente o administrador geral pelo controle administrativo. Separar consumo apurado, estimativas e reservas pendentes para evitar dupla contagem. Definir orçamento e faixas de alerta após estimar volumes, medir carga e avaliar preços, antes de contratar."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Uma EC2 com Docker Compose e metas de recuperação.",
      "esperado": "Testar consultas durante importações, processamento documental e geração de embeddings. Medir latência, filas, CPU e memória. Se a disputa persistir após aplicar limites, separar a carga pesada conforme as medições."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Publicação controlada pelo GitHub Actions.",
      "esperado": "Executar no GitHub após autorização de publicação. Com a aplicação disponível, testar migrações, aprovação, falha de implantação, reversão, suspensão, alertas e recuperação em ambiente isolado. As simulações locais não substituem esses ensaios."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Controle de custos e expansão autorizada.",
      "esperado": "Simular aumento de consumo, medir as projeções e conferir os alertas sem contratar recursos."
    }
  },
  "arquiteturas": [
    "ARQ-12.01",
    "ARQ-12.02",
    "ARQ-12.03"
  ]
}
```

## Objetivo e limites

Verificar as decisões de recuperação, publicação e orçamento. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-386 · Executar o benchmark da REV-09 antes de dimensionar a EC2 e comparar o custo mensal das alternativas conforme a ARQ-12.
- ADR-386 · Ensaiar a perda da máquina e a recuperação coordenada de dados. Registrar tempos e consistência. Se as metas forem inviáveis, revisar arquitetura e custo antes da produção.
- ADR-386 · As metas estão aprovadas. Os ensaios, o dimensionamento e o orçamento permanecem pendentes.
- ADR-388 · Esgotar a cota de uma finalidade e testar a preservação dos serviços essenciais e o isolamento entre usuários.
- ADR-388 · Comparar carga mista antes e depois de ajustar os limites. Registrar a justificativa e a autorização de qualquer expansão conforme L02, L13 e L15.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0886** — Revisar infrastructure e ci. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.
- **performance** — Registrar carga sintética, ambiente, configuração, tempo e custo. Comparar com metas documentadas e distinguir medições de metas ainda não aprovadas.

Fontes · [ADR-386](../../adr/ADR-386.md) · [ARQ-12-operations](../../architecture/ARQ-12-operations.md) · [ADR-387](../../adr/ADR-387.md) · [ADR-388](../../adr/ADR-388.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
