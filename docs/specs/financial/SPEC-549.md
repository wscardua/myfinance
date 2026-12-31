# SPEC-549 — Posições, trânsito e preços de criptoativos

```yaml
{
  "id": "SPEC-549",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-049.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-050.md",
    "docs/adr/ADR-051.md",
    "docs/adr/ADR-052.md",
    "docs/adr/ADR-053.md",
    "docs/adr/ADR-054.md",
    "docs/adr/ADR-055.md",
    "docs/adr/ADR-087.md",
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
    "TASK-0549": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-049",
    "ADR-050",
    "ADR-051",
    "ADR-052",
    "ADR-053",
    "ADR-054",
    "ADR-055"
  ],
  "requisitos": {
    "FR-001": "ADR-049 · Na FEATURE 32, cada ativo confirmado possui um identificador interno estável no workspace. As carteiras referenciam esse cadastro e preservam quantidades e históricos próprios. Nome e símbolo servem para apresentação. O catálogo é distinto das moedas ISO 4217 da FEATURE 29.",
    "FR-002": "ADR-050 · Na FEATURE 32, representar cada conta de corretora ou carteira pessoal por um cadastro independente no workspace. Permitir várias carteiras na mesma instituição. Cada uma reúne posições em diferentes ativos e redes, com extrato e histórico próprios.",
    "FR-003": "ADR-051 · Registrar a escala validada de cada ativo no catálogo do workspace. Para uma escala inteira não negativa s, a unidade mínima é 10⁻ˢ. Financial valida no servidor se a quantidade é múltipla exata dessa unidade. Uma taxa paga em outro ativo segue a escala do ativo usado no pagamento.",
    "FR-004": "ADR-052 · Na FEATURE 32, Financial registra a negociação realizada externamente como uma operação financeira com identidade única. Vincular a saída, a entrada e as taxas. Preservar em cada parte a conta ou carteira, a unidade, a quantidade original, a referência de origem e a data efetiva de liquidação. Registrar o preço unitário e sua moeda quando conhecidos.",
    "FR-005": "ADR-053 · Aplicar o trânsito seletivo às transferências próprias da FEATURE 32. Uma operação vincula origem, destino, quantidades debitadas e recebidas, taxas e respectivas unidades, datas e horas conhecidas, rede quando informada, situação e observações. O identificador externo da transação (TxID) é opcional. O controle é manual e sem custódia.",
    "FR-006": "ADR-054 · Manter histórico e prioridade do preço manual. ADR-087 substitui apenas a vedação de coleta.",
    "FR-007": "ADR-055 · Financial mantém o livro lógico único do workspace no PostgreSQL. Vincula à mesma operação as partidas monetárias e as partidas auxiliares de quantidade da FEATURE 32. Os contratos monetários continuam válidos."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Catálogo de criptoativos compartilhado no workspace.",
      "esperado": "Com acesso a três carteiras contendo 0,03, 0,02 e 0,01 BTC do mesmo ativo confirmado, apresentar 0,06 BTC. Com acesso apenas às duas primeiras, apresentar 0,05 BTC sem revelar a terceira."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Carteiras por local de guarda com múltiplos ativos e redes.",
      "esperado": "Uma corretora com 0,03 BTC e 1,5 ETH, uma carteira de software com 0,5 ETH, uma carteira de hardware com 0,02 BTC e 2 ETH e outra corretora com 0,01 BTC totalizam 0,06 BTC e 4 ETH. Ao retirar a carteira de hardware da seleção, os totais passam a 0,04 BTC e 2 ETH."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Escala decimal por criptoativo.",
      "esperado": "Aplicar o ADR-037 com strings decimais no Protobuf, Decimal no servidor e NUMERIC no PostgreSQL. Excluir float e double dos cálculos financeiros. Validar finitude, magnitude e escala antes da gravação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Compras, vendas e trocas de criptoativos como operações compostas.",
      "esperado": "Compra. Associar o débito monetário à aquisição do ativo. Separar o principal da taxa. Vincular o débito já importado sem repetir a saída."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Transferências de criptoativos com taxas discriminadas.",
      "esperado": "Débito total de 0,0200 BTC com taxa incluída de 0,0001 BTC deixa 0,0199 BTC em trânsito. Após crédito de 0,0150 BTC, restam 0,0049 BTC. Repetir a confirmação do primeiro crédito preserva o residual. Receber os 0,0049 BTC restantes zera o trânsito."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Conferir o limite vigente de ADR-054.",
      "esperado": "Com preço manual válido, não substituí-lo pela coleta. Sem preço manual aplicável, usar preço automático elegível."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Partidas auxiliares de quantidade e consolidação patrimonial.",
      "esperado": "Na compra sem taxas, o débito bancário de R$ 4.000 tem contrapartida monetária técnica de R$ 4.000. A entrada de 0,01 BTC tem contrapartida técnica de 0,01 BTC em sentido oposto. As duas contrapartidas ficam fora do patrimônio. Com R$ 6.000 restantes no banco, a avaliação de R$ 4.000 resulta em R$ 10.000. Atualizar a avaliação para R$ 4.500 eleva o total para R$ 10.500 sem alterar a quantidade ou o banco."
    }
  },
  "arquiteturas": [
    "ARQ-05.30",
    "ARQ-05.31",
    "ARQ-05.32",
    "ARQ-05.33",
    "ARQ-05.34",
    "ARQ-05.35",
    "ARQ-05.36"
  ]
}
```

## Objetivo e limites

Verificar as decisões de posições, trânsito e preços de criptoativos. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-049 · Manter separados dois tokens de mesmo símbolo com contratos distintos na mesma rede. Também separar tokens de redes distintas com o mesmo identificador de contrato.
- ADR-049 · Uma posição informada apenas por um símbolo ambíguo não deve alterar os totais de nenhum dos ativos candidatos.
- ADR-050 · Um saldo único de 1.000 USDT com três opções de saque continua sendo um único saldo de 1.000 USDT. Se faltar confirmação da identidade técnica, manter o valor informado no extrato sem atribuí-lo a uma rede arbitrária.
- ADR-051 · A MD-06 adota NUMERIC sem escala fixa na coluna. Financial e PostgreSQL validam finitude, magnitude e escala conforme a política versionada da unidade e da finalidade. Rejeitar frações incompatíveis sem arredondamento implícito. Dimensionar os limites antes das migrações.
- ADR-053 · Enviar e receber 1.000 USDT com uma cobrança separada de 0,001 ETH preserva o total de USDT e reduz a posição em ETH em 0,001.
- ADR-053 · Com 1 BTC inicial e envio de 0,5 BTC sem taxa, o total durante o trânsito é 0,5 BTC na origem mais 0,5 BTC em trânsito. Depois do crédito, os mesmos 0,5 BTC passam ao destino.
- ADR-055 · A MD-07 mantém a quantidade atual por workspace, carteira e ativo em financial.crypto_positions, atualizada na mesma transação das partidas auxiliares. As partidas são a fonte oficial para reconstrução e consultas históricas. Uma nova cotação altera apenas a avaliação.
- ADR-055 · Em outro cenário, R$ 20.000 em conta corrente, R$ 15.000 em poupança e R$ 10.000 de saldo internacional convertido somam R$ 45.000. As posições avaliadas em R$ 25.000, R$ 12.000 e R$ 8.000 acrescentam R$ 45.000. Deduzindo R$ 5.000 em obrigações reconhecidas dos R$ 90.000 de ativos, o patrimônio líquido é R$ 85.000.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0549** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-049](../../adr/ADR-049.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-050](../../adr/ADR-050.md) · [ADR-051](../../adr/ADR-051.md) · [ADR-052](../../adr/ADR-052.md) · [ADR-053](../../adr/ADR-053.md) · [ADR-054](../../adr/ADR-054.md) · [ADR-055](../../adr/ADR-055.md) · [ADR-087](../../adr/ADR-087.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
