# SPEC-233 — PB-33 · Cobertura insuficiente de reservas

```yaml
{
  "id": "SPEC-233",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/33-reservas.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-185.md",
    "docs/data-model/12-planejamento.md",
    "docs/contracts/01-gravacoes.md",
    "docs/ux/13-meta-projeto.md",
    "docs/ux/43-encerramento-projetos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0233": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-33"
  ],
  "requisitos": {
    "FR-001": "Mostrar contas autorizadas na mesma moeda e sugerir quanto cada uma poderia cobrir.",
    "FR-002": "Verificar o limite da decisão PB-33."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Cobertura insuficiente de reservas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Uma reserva de R$ 1.000 está vinculada à conta A. Após um débito, restam R$ 800 elegíveis. Se a conta B tiver R$ 300 livres, sugerir que R$ 200 da reserva passem a ser cobertos por B. O usuário pode ajustar ou recusar. A reserva continua em R$ 1.000 e os saldos bancários permanecem iguais aos registrados após o débito."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Sugerir cobertura com conta não autorizada.",
      "esperado": "Nenhum valor privado integra a sugestão."
    }
  }
}
```

## Objetivo e limites

Verificar Cobertura insuficiente de reservas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Uma reserva de R$ 1.000 está vinculada à conta A. Após um débito, restam R$ 800 elegíveis. Se a conta B tiver R$ 300 livres, sugerir que R$ 200 da reserva passem a ser cobertos por B. O usuário pode ajustar ou recusar. A reserva continua em R$ 1.000 e os saldos bancários permanecem iguais aos registrados após o débito.

Quando várias reservas compartilham a conta, mostrar a insuficiência da conta e pedir ao usuário que selecione a reserva a ajustar. Não presumir qual meta ou projeto deve ceder cobertura.

**Amostra de mensagens da referência**

- GetGoalProjectProgress · 1 · workspace_id, 2 · goal_id e 3 · project_id strings UUID, 4 · reference_date CivilDate · Retornar GoalProjectProgress para a mesma data e moeda de referência.
- GoalProjectProgress · 1 · goal e 2 · project ProgressIndicator, 3 · reference_date CivilDate, 4 · shared_reserve bool, 5 · coverage_warning string opcional · Identificar reserva comum pelo vínculo. Sinalizar separadamente insuficiência de cobertura bancária sem expor contas privadas.
- ProgressIndicator · 1 · reference Money, 2 · reserved Money, 3 · percentage string decimal opcional, 4 · missing Money, 5 · unavailable_reason string opcional · Referência igual ao alvo ou orçamento conforme o indicador. Calcular o percentual sobre referência positiva e limitar o valor faltante ao mínimo de zero. Se faltarem dados, omitir os valores indisponíveis e indicar o motivo.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0233** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [33-reservas](../../contracts/33-reservas.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-185](../../adr/ADR-185.md) · [12-planejamento](../../data-model/12-planejamento.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [13-meta-projeto](../../ux/13-meta-projeto.md) · [43-encerramento-projetos](../../ux/43-encerramento-projetos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
