# SPEC-055 — Administração e governança

```yaml
{
  "id": "SPEC-055",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/business-rules/05-administracao-governanca.md",
    "docs/business-rules/REVIEW.md",
    "docs/adr/ADR-061.md",
    "docs/adr/ADR-062.md",
    "docs/adr/ADR-063.md",
    "docs/adr/ADR-086.md",
    "docs/adr/ADR-192.md",
    "docs/adr/ADR-234.md",
    "docs/adr/ADR-235.md",
    "docs/adr/ADR-345.md",
    "docs/adr/ADR-388.md",
    "docs/data-model/16-consumo-ia.md",
    "docs/ux/30-cotas-ia.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0055": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "RN-05.01"
  ],
  "requisitos": {
    "FR-001": "RN-05.01 · Exigir simultaneamente margem diária e mensal nos limites configuráveis por usuário, finalidade e workspace. Aplicar dias e meses civis em UTC. Verificar e reservar em todos os limites aplicáveis na mesma transação. Uma tentativa conta uma vez em cada período, sem somar os dois controles como gastos distintos. Uma nova tentativa cobrável exige nova verificação.",
    "FR-002": "Manter interfaces MCP separadas para administração e usuários. Verificar no servidor o acesso ao workspace, à ferramenta e a cada recurso, inclusive em execuções automáticas. O MFA permanece como melhoria futura.",
    "FR-003": "Reservar o painel de feedback ao administrador geral. O usuário controla a própria avaliação e envia sugestões e pedidos de suporte pela Central de Ajuda e Sugestões. Na V1.0, o administrador geral atende diretamente, sem revisor ou delegação.",
    "FR-004": "Aplicar os limites por tarefa e a reserva por tentativa. Preservar o orçamento separado de avaliações e as funções determinísticas, operações financeiras essenciais e backups conforme o ADR-388. Ampliar capacidade contratada exige aprovação explícita."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Esgotar só a cota mensal e virar o dia.",
      "esperado": "Margem diária renovada não libera consumo sem margem mensal."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, manter interfaces MCP separadas para administração e usuários. Verificar no servidor o acesso ao workspace, à ferramenta e a cada recurso, inclusive em execuções automáticas. O MFA permanece como melhoria futura. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, reservar o painel de feedback ao administrador geral. O usuário controla a própria avaliação e envia sugestões e pedidos de suporte pela Central de Ajuda e Sugestões. Na V1.0, o administrador geral atende diretamente, sem revisor ou delegação. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, aplicar os limites por tarefa e a reserva por tentativa. Preservar o orçamento separado de avaliações e as funções determinísticas, operações financeiras essenciais e backups conforme o ADR-388. Ampliar capacidade contratada exige aprovação explícita. Na perda de permissão, não expor o recurso nem seus derivados privados."
    }
  }
}
```

## Objetivo e limites

Aplicar as regras do bloco em todos os casos de uso que alterem o resultado.

## Fluxo e invariantes

### RN-05.01 · Renovação das cotas de IA

Exigir simultaneamente margem diária e mensal nos limites configuráveis por usuário, finalidade e workspace. Aplicar dias e meses civis em UTC. Verificar e reservar em todos os limites aplicáveis na mesma transação. Uma tentativa conta uma vez em cada período, sem somar os dois controles como gastos distintos. Uma nova tentativa cobrável exige nova verificação.

A cota diária se renova à meia-noite UTC e a mensal no primeiro dia do mês, sem acumular sobras. Manter pendências no período de origem até a [conciliação](../../adr/ADR-062.md). Se faltar margem, impedir a chamada, informar o motivo e a próxima renovação aplicável e manter as alternativas manuais. A renovação não dispara reenvio automático.

A [UX-30](../../ux/30-cotas-ia.md) limita as chamadas automáticas opcionais dentro de cada cota compartilhada de IA. Sem teto automático definido, suspendê-las nessa cota. Pedidos diretos podem usar o saldo geral disponível, respeitando todos os demais limites. O teto adicional não amplia o orçamento.

A [MD-16](../../data-model/16-consumo-ia.md) mantém o consumo apurado e as reservas pendentes por cota e período UTC na mesma transação dos registros da tentativa. O histórico permite reconstruir os totais. Contar cada tentativa uma única vez nos relatórios de gasto, mesmo quando ela afeta várias cotas.

**Exemplo de verificação.** Se a margem diária acabar na terça e ainda houver margem mensal, uma nova tentativa pode ser admitida na quarta após a renovação, desde que passe nas outras verificações. Se o limite mensal também estiver esgotado, a renovação diária não basta.

Se uma tentativa reservada no último dia do mês receber confirmação no mês seguinte, substituir a reserva pelo consumo apurado nos períodos originais. Reprocessar a confirmação não duplica o custo.

Os valores e as faixas de alerta continuam pendentes de medição e orçamento conforme [L15](../../architecture/GAPS.md). Esta decisão não autoriza contratação, publicação ou gasto.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0055** — Adicionar testes de domínio antes de integrar a regra ao transporte. Verificar a revisão dos consumidores indicados nas fontes.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [05-administracao-governanca](../../business-rules/05-administracao-governanca.md) · [REVIEW](../../business-rules/REVIEW.md) · [ADR-061](../../adr/ADR-061.md) · [ADR-062](../../adr/ADR-062.md) · [ADR-063](../../adr/ADR-063.md) · [ADR-086](../../adr/ADR-086.md) · [ADR-192](../../adr/ADR-192.md) · [ADR-234](../../adr/ADR-234.md) · [ADR-235](../../adr/ADR-235.md) · [ADR-345](../../adr/ADR-345.md) · [ADR-388](../../adr/ADR-388.md) · [16-consumo-ia](../../data-model/16-consumo-ia.md) · [30-cotas-ia](../../ux/30-cotas-ia.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
