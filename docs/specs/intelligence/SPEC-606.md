# SPEC-606 — Compras, privacidade e amostras

```yaml
{
  "id": "SPEC-606",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-106.md",
    "docs/architecture/ARQ-07-memory.md",
    "docs/adr/ADR-107.md",
    "docs/adr/ADR-108.md",
    "docs/adr/ADR-109.md",
    "docs/adr/ADR-110.md",
    "docs/adr/ADR-111.md",
    "docs/adr/ADR-112.md",
    "docs/adr/ADR-113.md",
    "docs/ai/STRATEGY.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0606": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-106",
    "ADR-107",
    "ADR-108",
    "ADR-109",
    "ADR-110",
    "ADR-111",
    "ADR-112",
    "ADR-113"
  ],
  "requisitos": {
    "FR-001": "ADR-106 · Excluir uma compra do aprendizado pessoal se a data de ocorrência ou a data do primeiro registro no workspace estiver em qualquer período de suspensão do aprendizado daquele usuário naquele espaço. A regra vale para compras registradas manualmente e por importação.",
    "FR-002": "ADR-107 · Para o filtro de suspensão do aprendizado pessoal, usar a data em que cada compra confirmada entrou pela primeira vez nos registros financeiros do workspace. Aplicar o critério por compra, inclusive quando a importação contém várias linhas.",
    "FR-003": "ADR-108 · Permitir que o usuário exclua uma compra específica do próprio aprendizado no workspace atual e desfaça a escolha no lançamento ou em Minhas Memórias. A escolha preserva o aprendizado das demais compras e as preferências dos outros membros.",
    "FR-004": "ADR-109 · Reunir em Minhas Memórias as compras que o próprio usuário excluiu individualmente do aprendizado no workspace atual. Permitir consultar a escolha, abrir o lançamento original e desfazer a exclusão por item. Manter o mesmo controle no lançamento.",
    "FR-005": "ADR-110 · Por padrão, uma compra compartilhada fica fora das inferências sobre hábitos pessoais. Cada membro autorizado pode indicar explicitamente, por compra e no workspace atual, que deseja considerá-la no próprio aprendizado. A escolha é privada e independente para cada membro.",
    "FR-006": "ADR-111 · Para uma compra compartilhada que o membro incluiu explicitamente no aprendizado pessoal, usar nas inferências monetárias apenas a parte individual confirmada e autorizada que o motor financeiro fornecer pelos contratos públicos. Continuam valendo as suspensões, exclusões e permissões aplicáveis.",
    "FR-007": "ADR-112 · Ao apresentar uma média pessoal de compras compartilhadas, informar quantas compras contribuíram para o cálculo, quantas ficaram fora dele e o percentual de cobertura sobre as compras elegíveis para análise de frequência no mesmo período e contexto.",
    "FR-008": "ADR-113 · Apresentar a variação entre médias pessoais de períodos diferentes somente após o servidor validar a comparabilidade das bases e a suficiência das evidências. Aplicar a cobertura por período. Para atualizações do mesmo período, preservar o ADR-085."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Data da compra e primeiro registro no aprendizado pessoal.",
      "esperado": "Considerar uma suspensão de 10 a 25 de janeiro. As duas datas estão no mesmo ano."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Primeiro registro efetivo de uma compra importada.",
      "esperado": "Com suspensão de 10 a 25 de janeiro, abrir a prévia em 15/01 e efetivar em 30/01. A compra de 05/01 passa pelo filtro temporal. A de 15/01 permanece excluída pela ocorrência."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Exclusão individual de uma compra do aprendizado pessoal.",
      "esperado": "Excluir uma compra de presente durante uma análise em segundo plano. Verificar que o total do mês continua incluindo a despesa e que a sugestão baseada nela fica indisponível até a reavaliação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Revisão das exclusões individuais em Minhas Memórias.",
      "esperado": "Excluir uma compra no lançamento e desfazer pela central. Conferir o estado nos dois locais e verificar que outra exclusão permanece ativa."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Participação explícita de compras compartilhadas no aprendizado pessoal.",
      "esperado": "Importar uma compra compartilhada com dois membros autorizados. Sem indicação explícita, verificar que a compra aparece no relatório do espaço e fica fora dos hábitos de ambos."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Parte individual confirmada nas inferências sobre compras compartilhadas.",
      "esperado": "Com uma compra de R$ 1.000 e partes confirmadas de R$ 600 e R$ 400, verificar que cada membro que optou pela participação usa somente a própria parte. Conferir que o relatório do espaço mantém uma compra de R$ 1.000."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Cobertura das médias pessoais de compras compartilhadas.",
      "esperado": "Com seis partes individuais que somam R$ 1.080,00 e quatro compras sem valor individual confirmado, conferir média de R$ 180,00 e cobertura de 60% para dez compras elegíveis."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Comparação de médias pessoais entre períodos com coberturas diferentes.",
      "esperado": "Em um caso com comparabilidade validada, conferir a variação de 25% entre médias observadas de R$ 200 e R$ 250 e exibir as coberturas de 9 em 10 e 6 em 10. Esses números são ilustrativos."
    }
  },
  "arquiteturas": [
    "ARQ-07.16",
    "ARQ-07.17",
    "ARQ-07.18",
    "ARQ-07.19",
    "ARQ-07.20",
    "ARQ-07.21",
    "ARQ-07.22",
    "ARQ-07.23"
  ]
}
```

## Objetivo e limites

Verificar as decisões de compras, privacidade e amostras. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-106 · Reprocessar a primeira compra em fevereiro. Verificar que a exclusão continua válida e que os totais financeiros permanecem iguais.
- ADR-107 · No mesmo lote, rejeitar uma linha e cancelar outra antes da efetivação. Verificar que nenhuma gera evidência de aprendizado.
- ADR-107 · Conciliar em 30/01 uma compra de 05/01 registrada manualmente em 12/01. Reimportar em fevereiro e conferir que o primeiro registro continua em 12/01, preservando a exclusão sem duplicar a compra.
- ADR-108 · Reimportar a compra e conferir que a escolha permanece restrita ao usuário e ao workspace de origem. Verificar que outra compra de mesmo valor no mesmo fornecedor continua independente.
- ADR-108 · Desfazer a exclusão de uma compra feita durante uma suspensão. Conferir que ela permanece fora do aprendizado pelo filtro temporal.
- ADR-109 · Revogar o acesso entre a listagem e a ação. Impedir a reversão e conferir que a compra deixou de aparecer nos resultados, filtros e contagens.
- ADR-109 · Desfazer a exclusão de uma compra abrangida pela suspensão. Conferir o aviso antes da ação e verificar que a compra permanece fora das inferências pessoais.
- ADR-110 · Um membro seleciona a compra. Conferir que o outro não recebe a preferência nem vê a escolha. Repetir com ambos selecionando a compra e verificar que o total financeiro continua inalterado.
- ADR-110 · Selecionar uma compra abrangida por suspensão ou exclusão individual. Verificar que a restrição continua vigente. Revogar o acesso durante uma tarefa e conferir que os resultados pessoais não usam a fonte restrita.
- ADR-111 · Considerar duas compras elegíveis da mesma categoria, uma com parte individual de R$ 120 e outra sem divisão confirmada. Verificar que a frequência inclui as duas e que o motor usa apenas a primeira no cálculo da média monetária.
- ADR-111 · Corrigir a divisão durante uma tarefa e conferir que a resposta não usa o valor anterior. Revogar o acesso à compra e verificar que ela deixa de orientar as inferências daquele membro.
- ADR-112 · Comparar períodos ou filtros incompatíveis e conferir a omissão da cobertura. Revogar o acesso a uma compra e verificar que as contagens antigas não são reutilizadas.
- ADR-112 · Conferir os casos sem compras elegíveis e sem valores confirmados. Verificar que uma amostra insuficiente para inferir hábitos não gera uma conclusão comportamental.
- ADR-113 · Repetir com as mesmas médias e coberturas, mas sem conseguir avaliar o efeito da ausência de valores de uma categoria relevante. Conferir que a resposta separa os períodos e omite a variação.
- ADR-113 · Revogar o acesso a uma das fontes durante a análise. Conferir que a resposta não expõe os resultados afetados nem permite deduzi-los pela diferença.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0606** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-106](../../adr/ADR-106.md) · [ARQ-07-memory](../../architecture/ARQ-07-memory.md) · [ADR-107](../../adr/ADR-107.md) · [ADR-108](../../adr/ADR-108.md) · [ADR-109](../../adr/ADR-109.md) · [ADR-110](../../adr/ADR-110.md) · [ADR-111](../../adr/ADR-111.md) · [ADR-112](../../adr/ADR-112.md) · [ADR-113](../../adr/ADR-113.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
