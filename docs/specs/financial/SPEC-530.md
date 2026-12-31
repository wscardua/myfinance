# SPEC-530 — Moedas, avaliação e precisão monetária

```yaml
{
  "id": "SPEC-530",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-030.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-031.md",
    "docs/adr/ADR-032.md",
    "docs/adr/ADR-033.md",
    "docs/adr/ADR-034.md",
    "docs/adr/ADR-035.md",
    "docs/adr/ADR-036.md",
    "docs/adr/ADR-037.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0530": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-030",
    "ADR-031",
    "ADR-032",
    "ADR-033",
    "ADR-034",
    "ADR-035",
    "ADR-036",
    "ADR-037"
  ],
  "requisitos": {
    "FR-001": "ADR-030 · Cada saldo individual tem uma moeda nativa. Cada partida informa valor e moeda. Em cada lançamento, o motor exige igualdade entre débitos e créditos separadamente para cada moeda. As operações cambiais vinculam as contrapartidas técnicas das moedas envolvidas à mesma conversão.",
    "FR-002": "ADR-031 · A administração mantém o catálogo global ISO 4217 e configura fontes e políticas padrão. Cada workspace escolhe sua moeda de referência e moedas habilitadas. Aceitar coleta automática, cotações manuais de usuários autorizados e taxas específicas das operações. Fica resolvida a questão funcional 3.",
    "FR-003": "ADR-032 · Uma liquidação pode envolver várias conversões. Cada alocação cambial identifica os valores nas moedas de caixa e do compromisso, preservando a taxa aplicada e sua origem. Compartilhar a conversão somente se as alocações pertencerem à mesma operação cambial comprovada, nas mesmas condições. Aplicar a pagamentos e recebimentos totais e parciais.",
    "FR-004": "ADR-033 · Financial calcula ganhos e perdas gerenciais com base nas alocações, posições abertas, bases históricas e taxas versionadas. Analytics pode manter agregações reconstruíveis. Identificar moeda de avaliação, períodos, corte de conhecimento e versões das regras e cotações utilizadas.",
    "FR-005": "ADR-034 · Adotar custo médio ponderado móvel para a avaliação gerencial de posições adquiridas em moeda estrangeira. Preservar as aquisições individuais e respectivas bases, datas, moedas e taxas. Obrigações continuam vinculadas às bases dos compromissos de origem.",
    "FR-006": "ADR-035 · Consolidar na referência configurada no workspace, permitindo consultas em outra moeda de apresentação. Preservar saldos nativos, valores liquidados e moedas originais de metas, projetos e orçamentos. Uma troca da referência permite reconstruir séries com as cotações de cada período e preserva as análises anteriores com suas referências.",
    "FR-007": "ADR-036 · Persistir no PostgreSQL o histórico das cotações utilizadas, respeitando as licenças das fontes. Consultar primeiro as observações armazenadas elegíveis. Preservar a data de referência, o instante de conhecimento e as versões anteriores. Uma falha de coleta não invalida uma taxa ainda vigente.",
    "FR-008": "ADR-037 · Centralizar no motor Financial as políticas versionadas de cálculo. Usar ROUND_HALF_EVEN como padrão interno. Quando uma regra contratual ou institucional exigir outro método, registrar sua origem, versão e ponto de aplicação. Preservar valores confirmados de liquidação e encaminhar divergências para revisão."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Balanceamento independente por moeda.",
      "esperado": "No exemplo de transferência, R$ 5.000 de principal a R$ 5 por dólar correspondem a US$ 1.000. Com R$ 10 de tarifa, a saída total é R$ 5.010. Substituir ambas as partidas em USD por US$ 900 preserva a igualdade contábil, mas deve sinalizar divergência econômica com a taxa contratada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Gestão cambial global e por workspace.",
      "esperado": "Uma referência local de 5,08 para USD → BRL deve afetar somente o workspace autorizado e o período aplicável. Manter inalterado um débito confirmado de R$ 512 por US$ 100. A seleção de fornecedores e frequência definitiva permanece aberta. O ADR-036 detalha defasagem e fontes alternativas."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Conversões vinculadas às alocações.",
      "esperado": "Liquidar dois compromissos em moedas diferentes. Recuperar o par e a taxa aplicada de cada alocação mesmo após nova cotação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Indicadores cambiais derivados.",
      "esperado": "Separar resultado cambial de consumo, receitas operacionais, encargos e fluxo de caixa. Somar o resultado realizado no período à mudança do não realizado entre os cortes, com base comparável e ganhos positivos e perdas negativas. Sinalizar dados insuficientes. O escopo é gerencial, sem definição fiscal."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Custo médio ponderado móvel.",
      "esperado": "Três aquisições de US$ 1.000 por R$ 5.000, R$ 5.200 e R$ 5.400 formam uma posição de US$ 3.000 com custo médio de R$ 5,20 por dólar. Converter US$ 1.000 por R$ 5.600, sem encargos, gera ganho de R$ 400 e deixa US$ 2.000 com custo de R$ 10.400."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Consolidação multimoedas por indicador.",
      "esperado": "No exemplo da ARQ-05.17.5, R$ 5.000 de abertura, R$ 1.020 de recebimentos e R$ 340 de valorização explicam o fechamento de R$ 6.360. O fluxo mantém a referência do dia do recebimento."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Histórico de cotações e contingência cambial.",
      "esperado": "Para reproduzir o conhecimento de 10/01, excluir uma cotação de 11/01 e uma revisão de 10/01 conhecida apenas em 12/01. Admitir a revisão numa reconstrução posterior conforme o ADR-019."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Precisão monetária e arredondamento.",
      "esperado": "Manter strings decimais no Protobuf, Decimal no backend e NUMERIC no PostgreSQL conforme ARQ-03 e ARQ-04. Validar finitude, magnitude e escala antes da persistência. Evitar arredondamento implícito no banco ou cliente."
    }
  },
  "arquiteturas": [
    "ARQ-05.17.1",
    "ARQ-05.17.2",
    "ARQ-05.17.3",
    "ARQ-05.17.4.1",
    "ARQ-05.17.4.2",
    "ARQ-05.17.5",
    "ARQ-05.17.6",
    "ARQ-05.18"
  ]
}
```

## Objetivo e limites

Verificar as decisões de moedas, avaliação e precisão monetária. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-030 · A MD-04 exige validação pelo motor Financial e conferência diferida no PostgreSQL antes da confirmação. Cada lançamento monetário deve ter pelo menos duas partidas e equilibrar débitos e créditos por moeda. Uma falha reverte toda a transação, inclusive as atualizações dos saldos atuais.
- ADR-031 · A MD-08 separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações.
- ADR-033 · No exemplo da ARQ-05.17.4, a última baixa realiza perda de R$ 90 e elimina perda em aberto de R$ 60. O efeito incremental é −R$ 30. A perda realizada acumulada é R$ 170, sem nova saída de caixa por reavaliação.
- ADR-034 · Uma alteração retroativa pode exigir recálculo das saídas posteriores. Manter rastreabilidade dos resultados conforme o ADR-033. A RN-01.02 aprovou a opção B para o agrupamento por conta e moeda. Transportar o custo proporcional nas transferências próprias na mesma moeda e sinalizar bases incompletas sem presumir custo zero.
- ADR-035 · Na UX-45, o responsável autorizado pode confirmar a troca mesmo com cobertura parcial ou indisponível. Apresentar antes da confirmação as lacunas do escopo autorizado. Uma consulta pessoal não muda o padrão do espaço.
- ADR-036 · EUR → USD a 1,10 e USD → BRL a 5,20 geram EUR → BRL a 5,72 para referências compatíveis. Uma perna inelegível invalida esse caminho.
- ADR-036 · A RN-01.03 admite na avaliação patrimonial até uma publicação diária perdida, conforme o calendário do par, apenas para a última taxa direta anterior após esgotar as alternativas vigentes. Provedores, calendários e combinações compatíveis continuam em especificação. A política de precisão segue na ARQ-05.18.
- ADR-037 · A MD-06 adota NUMERIC sem escala fixa na coluna. Financial e PostgreSQL validam finitude, magnitude e escala conforme a política versionada da unidade e da finalidade. Rejeitar frações incompatíveis sem arredondamento implícito. Dimensionar os limites antes das migrações.

- ADR-032 · FX-01 · Identificar explicitamente valor e moeda de cada ponta da alocação.

- ADR-032 · FX-02 · Toda alocação entre moedas distintas referencia sua conversão, ainda que pendente de confirmação.

- ADR-032 · FX-03 · Na moeda de caixa, a soma das alocações, encargos incluídos e resíduos deve corresponder à movimentação, respeitados os sinais.

- ADR-032 · FX-04 · Controlar baixas e saldo pendente na moeda original do compromisso.

- ADR-032 · FX-05 · Tratar explicitamente excedentes antes de alocar valores superiores ao saldo devido.

- ADR-032 · FX-06 · Identificar tarifas e impostos separadamente e impedir dupla contabilização.

- ADR-032 · FX-07 · Balancear cada lançamento por moeda conforme o ADR-030.

- ADR-032 · FX-08 · Preservar os valores liquidados diante de novas cotações.

- ADR-032 · FX-09 · Manter valores previstos e confirmados distinguíveis.

- ADR-032 · FX-10 · Excluir recursos em trânsito da disponibilidade imediata até a confirmação do crédito.

- ADR-032 · FX-11 · Impedir que reprocessamentos dupliquem conversões ou baixas.

- ADR-032 · FX-12 · Manter diferenças e encargos desconhecidos rastreáveis até a resolução.

- ADR-037 · PREC-01 · As parcelas somam o total contratado.

- ADR-037 · PREC-02 · Os rateios somam o valor original.

- ADR-037 · PREC-03 · Cada moeda apresenta equilíbrio exato entre débitos e créditos.

- ADR-037 · PREC-04 · A reversão integral neutraliza os efeitos do lançamento original.

- ADR-037 · PREC-05 · O transporte de ida e volta preserva valor e moeda.

- ADR-037 · PREC-06 · A persistência e leitura preservam o valor financeiro.

- ADR-037 · PREC-07 · Arredondar novamente na mesma escala preserva o resultado.

- ADR-037 · PREC-08 · Os mesmos dados e a mesma ordem de desempate produzem a mesma distribuição.

- ADR-037 · PREC-09 · Valores negativos respeitam a política de sinal.

- ADR-037 · PREC-10 · O valor respeita a escala da moeda e da operação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0530** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-030](../../adr/ADR-030.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-031](../../adr/ADR-031.md) · [ADR-032](../../adr/ADR-032.md) · [ADR-033](../../adr/ADR-033.md) · [ADR-034](../../adr/ADR-034.md) · [ADR-035](../../adr/ADR-035.md) · [ADR-036](../../adr/ADR-036.md) · [ADR-037](../../adr/ADR-037.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
