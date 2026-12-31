# SPEC-538 — Componentes, reservas e controle de escrita

```yaml
{
  "id": "SPEC-538",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-038.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/adr/ADR-039.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-042.md",
    "docs/adr/ADR-043.md",
    "docs/adr/ADR-044.md",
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
    "TASK-0538": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-038",
    "ADR-039",
    "ADR-040",
    "ADR-041",
    "ADR-042",
    "ADR-043",
    "ADR-044"
  ],
  "requisitos": {
    "FR-001": "ADR-038 · Preservar o principal e identificar separadamente tarifas, impostos, juros, multas, descontos, abatimentos e demais ajustes. Agrupar componentes compatíveis no mesmo lançamento quando pertencem ao mesmo fato e à mesma data de efeito. Vincular lançamentos próprios quando os efeitos forem independentes. Manter a origem documental e a identidade de cada componente.",
    "FR-002": "ADR-039 · Representar cada transferência própria como uma operação de negócio com origem e destino individualmente identificáveis. Quando as duas pontas forem confirmadas juntas e tiverem a mesma data de efeito, registrar um lançamento direto. Se a saída ocorrer antes do recebimento ou as datas divergirem, registrar os efeitos separadamente e controlar o trânsito na moeda comprovada. Excluir o trânsito da disponibilidade imediata.",
    "FR-003": "ADR-040 · Permitir múltiplas reservas por workspace e alocações N:M entre reservas e contas autorizadas. Financial mantém estrutura auxiliar e histórico auditável de constituições, reforços, liberações, realocações e utilizações. A decisão resolve a questão funcional 2 da FEATURE 02. O refinamento de 29/12/2026 aprovou o agrupamento de contas com saldos próprios. As reservas continuam representando destinações de recursos existentes.",
    "FR-004": "ADR-041 · O motor financeiro calcula quanto dos recursos atuais está livre até uma data de corte inclusiva escolhida pelo usuário. Oferecer hoje, fim do mês, próximos 30, 60 ou 90 dias e data personalizada. Exibir a data efetiva do corte.",
    "FR-005": "ADR-042 · As contas começam com os períodos abertos. Um usuário autorizado pode proteger os movimentos de uma conta até uma data inclusiva. O fechamento mantém extratos e relatórios acessíveis conforme as permissões vigentes. O ciclo de fechamento de faturas continua independente.",
    "FR-006": "ADR-043 · O motor financeiro verifica as permissões do workspace e dos recursos, o estado, os vínculos e os efeitos do registro antes de autorizar a ação. Toda alteração com efeito financeiro em período fechado exige reabertura autorizada.",
    "FR-007": "ADR-044 · Distinguir a repetição de uma intenção da disputa entre intenções diferentes. Aplicar os contratos da ARQ-03 e as REV-04 e REV-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Componentes financeiros e agrupamento contábil.",
      "esperado": "Transferir 500 com tarifa de 5. O principal não integra consumo e a tarifa permanece separada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Transferências próprias com trânsito seletivo.",
      "esperado": "No exemplo de R$ 1.000 enviados com R$ 10 de tarifa, um crédito parcial de R$ 600 deixa R$ 400 em trânsito. Reprocessar esse crédito não reduz o residual. Ao confirmar os R$ 400 restantes, o trânsito zera e o saldo conjunto das contas diminui apenas R$ 10."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Reservas virtuais por conta e moeda.",
      "esperado": "Reservar 100 em conta com 500 livres. Livro e saldo nativo permanecem em 500 e o valor livre cai para 400."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Saldo livre por horizonte configurável.",
      "esperado": "No caso da hospedagem, os R$ 600 cobertos já fazem parte da reserva. Ao pagar R$ 1.000 e consumir R$ 600 da reserva, o saldo livre permanece em R$ 6.600 para o mesmo corte."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Fechamento opcional de períodos por conta.",
      "esperado": "O motor financeiro verifica no servidor as permissões do workspace e de cada recurso, as contas envolvidas e as datas de efeito de toda a operação. Aplicar a mesma regra a ações manuais, importações, automações e workers. Propostas financeiras da IA também exigem confirmação do usuário e validação pelo servidor."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Exclusão conforme a natureza e o estado do registro.",
      "esperado": "Para uma obrigação de R$ 1.000 com R$ 400 pagos, a dispensa dos R$ 600 restantes zera o saldo pendente. O extrato mantém a saída de R$ 400. Uma devolução real, se ocorrer, tem data e registro próprios. A ARQ-05.24 preserva a distinção entre cancelamento e reversão."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Idempotência e controle híbrido de concorrência.",
      "esperado": "Após perda da resposta de uma despesa de R$ 250 já confirmada, a repetição autorizada retorna o resultado original. O extrato contém uma única saída de R$ 250."
    }
  },
  "arquiteturas": [
    "ARQ-05.19",
    "ARQ-05.20",
    "ARQ-05.21",
    "ARQ-05.22",
    "ARQ-05.23",
    "ARQ-05.24",
    "ARQ-05.25"
  ]
}
```

## Objetivo e limites

Verificar as decisões de componentes, reservas e controle de escrita. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-044 · No exemplo de duas baixas, a segunda alocação de R$ 400 excede os R$ 200 restantes. Recusá-la preserva os pagamentos reais e permite resolver valores sem destinação conforme o ADR-029.
- ADR-044 · Repetir a mesma chave com outro valor deve gerar conflito. Revogar o acesso antes da repetição deve impedir a leitura do resultado anterior.

- ADR-038 · COMP-01 · Cada componente identifica valor e moeda.

- ADR-038 · COMP-02 · Preservar o valor original e permitir reconstruir o atualizado.

- ADR-038 · COMP-03 · Nunca somar novamente um componente já incluído no total.

- ADR-038 · COMP-04 · Componentes informativos não alteram o valor financeiro.

- ADR-038 · COMP-05 · Uma estimativa isolada não gera efeito financeiro realizado.

- ADR-038 · COMP-06 · Balancear todos os lançamentos por moeda conforme o ADR-030.

- ADR-038 · COMP-07 · Reconciliar os componentes aplicáveis com o total na moeda e na ponta correspondentes.

- ADR-038 · COMP-08 · Corrigir efeitos contabilizados conforme o ADR-024.

- ADR-038 · COMP-09 · Distinguir encargos reconhecidos dos efetivamente pagos.

- ADR-038 · COMP-10 · Em baixas parciais, não inventar a apropriação entre principal e encargos.

- ADR-038 · COMP-11 · Aplicar idempotência e conciliação aos componentes importados.

- ADR-038 · COMP-12 · Preservar origem, evidências e histórico de alterações.

- ADR-040 · RES-01 · Uma alocação virtual não altera o saldo registrado da conta.

- ADR-040 · RES-02 · Reservar recursos não gera receita nem despesa.

- ADR-040 · RES-03 · Movimentações exclusivamente virtuais não geram partidas no ledger principal.

- ADR-040 · RES-04 · Toda alocação identifica conta, moeda e valor.

- ADR-040 · RES-05 · O mesmo recurso não pode financiar simultaneamente duas reservas independentes.

- ADR-040 · RES-06 · Novas alocações devem respeitar o montante elegível ainda não reservado na conta.

- ADR-040 · RES-07 · Registrar fatos financeiros reais mesmo quando causarem insuficiência de cobertura.

- ADR-040 · RES-08 · Evidenciar insuficiências até a resolução, sem reduzir reservas silenciosamente.

- ADR-040 · RES-09 · Rastrear cada utilização confirmada e seu vínculo financeiro.

- ADR-040 · RES-10 · Deduzir apenas uma vez o valor comum entre reserva e compromisso.

- ADR-040 · RES-11 · Preservar valores nas moedas nativas das alocações.

- ADR-040 · RES-12 · Garantir atomicidade e histórico das realocações.

- ADR-040 · RES-13 · Excluir limites de crédito da cobertura de reservas.

- ADR-040 · RES-14 · Excluir recursos em trânsito das novas alocações disponíveis.

- ADR-040 · RES-15 · Respeitar permissões dos recursos em todas as operações e consultas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0538** — Revisar backend/src/finance/modules/financial e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-038](../../adr/ADR-038.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [ADR-039](../../adr/ADR-039.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-042](../../adr/ADR-042.md) · [ADR-043](../../adr/ADR-043.md) · [ADR-044](../../adr/ADR-044.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
