# SPEC-052 — Planejamento

```yaml
{
  "id": "SPEC-052",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/business-rules/02-planejamento.md",
    "docs/business-rules/REVIEW.md",
    "docs/adr/ADR-041.md",
    "docs/adr/ADR-045.md",
    "docs/adr/ADR-242.md",
    "docs/adr/ADR-244.md",
    "docs/features/FEATURE-07.md",
    "docs/features/FEATURE-12.md",
    "docs/features/FEATURE-13.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/features/FEATURE-16.md",
    "docs/ux/35-criacao-recorrencias.md",
    "docs/ux/44-orcamentos-recorrentes.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "security"
  ],
  "tarefas": {
    "TASK-0052": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "RN-02.01",
    "RN-02.02"
  ],
  "requisitos": {
    "FR-001": "RN-02.01 · Partir do caixa realizado no corte. Usar o saldo livre como indicador separado para evitar deduções duplicadas. Sem nova data prevista, incluir o residual vencido a pagar uma vez no primeiro dia da projeção e mostrar o residual vencido a receber à parte, fora do saldo. Identificar a hipótese na composição do saldo. Usar a nova data prevista quando informada, sem modificar o vencimento original. Recalcular após baixas e cancelamentos. A projeção não efetua pagamentos nem altera o livro financeiro.",
    "FR-002": "RN-02.02 · Usar as três últimas ocorrências comparáveis, integralmente liquidadas e autorizadas da mesma série e moeda. Aplicar o mínimo no otimista, a média aritmética no provável e o máximo no pessimista. Identificar a faixa como histórico observado, sem atribuir probabilidades. O motor financeiro fornece os valores e Planning compõe cada cenário separadamente.",
    "FR-003": "Comparar orçamento e custos do projeto por competência. O acúmulo por categoria é opcional e transfere apenas margem positiva. Essa margem não gera entrada prevista.",
    "FR-004": "Na UX-44, a exceção substitui a base do período. Somar ao valor aplicável a margem positiva transportada e o saldo líquido dos remanejamentos. Subtrair despesas reconhecidas para obter a margem restante. Recalcular o transporte opcional enquanto houver efeito, inclusive após o fim da mudança de base.",
    "FR-005": "No fluxo projetado, o compromisso substitui a estimativa correspondente. Após baixa parcial, projetar apenas o residual. Contar parcelas incluídas em faturas uma vez.",
    "FR-006": "Medir o avanço da meta pelo seu alvo e a cobertura do projeto pelo orçamento. O vínculo não duplica reservas.",
    "FR-007": "Manter simulações separadas dos fatos realizados. Comparar cenários sem somá-los. Preservar moeda, precisão decimal e histórico liquidado."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Projetar pagamento e recebimento vencidos sem nova data.",
      "esperado": "Saída no primeiro dia, entrada separada e nenhum efeito no caixa realizado."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Usar três despesas de 80, 100 e 120 da mesma série.",
      "esperado": "Cenários otimista, provável e pessimista usam 80, 100 e 120, respectivamente."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, comparar orçamento e custos do projeto por competência. O acúmulo por categoria é opcional e transfere apenas margem positiva. Essa margem não gera entrada prevista. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, na UX-44, a exceção substitui a base do período. Somar ao valor aplicável a margem positiva transportada e o saldo líquido dos remanejamentos. Subtrair despesas reconhecidas para obter a margem restante. Recalcular o transporte opcional enquanto houver efeito, inclusive após o fim da mudança de base. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, no fluxo projetado, o compromisso substitui a estimativa correspondente. Após baixa parcial, projetar apenas o residual. Contar parcelas incluídas em faturas uma vez. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, medir o avanço da meta pelo seu alvo e a cobertura do projeto pelo orçamento. O vínculo não duplica reservas. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, manter simulações separadas dos fatos realizados. Comparar cenários sem somá-los. Preservar moeda, precisão decimal e histórico liquidado. Na perda de permissão, não expor o recurso nem seus derivados privados."
    }
  }
}
```

## Objetivo e limites

Aplicar as regras do bloco em todos os casos de uso que alterem o resultado.

## Fluxo e invariantes

### RN-02.01 · Compromissos vencidos no fluxo projetado

Partir do caixa realizado no corte. Usar o [saldo livre](../../adr/ADR-041.md) como indicador separado para evitar deduções duplicadas. Sem nova data prevista, incluir o residual vencido a pagar uma vez no primeiro dia da projeção e mostrar o residual vencido a receber à parte, fora do saldo. Identificar a hipótese na [composição do saldo](../../adr/ADR-244.md). Usar a nova data prevista quando informada, sem modificar o vencimento original. Recalcular após baixas e cancelamentos. A projeção não efetua pagamentos nem altera o livro financeiro.

**Exemplo de verificação.** Com R$ 2.000 em caixa, R$ 700 a pagar e R$ 500 a receber, ambos vencidos sem nova data, o cenário provável começa com R$ 1.300 após a saída projetada. Se o usuário prever o recebimento para sexta, o saldo projetado sobe para R$ 1.800 nessa data, sem outros movimentos.

**Baixa parcial.** Se o usuário já pagou R$ 200 dos R$ 700 e o caixa passou a R$ 1.800, restam R$ 500 a projetar. Antes da entrada prevista, o saldo projetado continua em R$ 1.300.

### RN-02.02 · Cenários para despesas variáveis

Usar as três últimas ocorrências comparáveis, integralmente liquidadas e autorizadas da mesma série e moeda. Aplicar o mínimo no otimista, a média aritmética no provável e o máximo no pessimista. Identificar a faixa como histórico observado, sem atribuir probabilidades. O motor financeiro fornece os valores e Planning compõe cada cenário separadamente.

Na [UX-35](../../ux/35-criacao-recorrencias.md), incluir no histórico apenas vínculos confirmados. Ordenar pela posição original, contar cada ocorrência uma vez e revalidar a autorização ao recalcular. Com menos de três ocorrências elegíveis, solicitar valor manual sem revelar o motivo de exclusão de dados privados.

Preservar estimativas manuais e ajustes individuais nos três cenários. Se faltarem dados para a média, solicitar valor manual. Ao confirmar o compromisso, substituir a estimativa correspondente em todos os cenários e projetar apenas o residual. Manter simulações e lançamentos efetivos separados.

**Exemplo de verificação.** Com despesas de R$ 180, R$ 210 e R$ 270, projetar R$ 180 no otimista, R$ 220 no provável e R$ 270 no pessimista. Uma cobrança confirmada de R$ 230 ainda em aberto substitui os três valores. Após uma baixa de R$ 80, restam R$ 150 em cada cenário.

Com apenas duas ocorrências elegíveis, solicitar a estimativa manual sem preencher a terceira com zero. Um ajuste individual de R$ 200 prevalece nos três cenários até a confirmação da cobrança, mesmo após recálculo da série.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0052** — Adicionar testes de domínio antes de integrar a regra ao transporte. Verificar a revisão dos consumidores indicados nas fontes.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [02-planejamento](../../business-rules/02-planejamento.md) · [REVIEW](../../business-rules/REVIEW.md) · [ADR-041](../../adr/ADR-041.md) · [ADR-045](../../adr/ADR-045.md) · [ADR-242](../../adr/ADR-242.md) · [ADR-244](../../adr/ADR-244.md) · [FEATURE-07](../../features/FEATURE-07.md) · [FEATURE-12](../../features/FEATURE-12.md) · [FEATURE-13](../../features/FEATURE-13.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [FEATURE-16](../../features/FEATURE-16.md) · [35-criacao-recorrencias](../../ux/35-criacao-recorrencias.md) · [44-orcamentos-recorrentes](../../ux/44-orcamentos-recorrentes.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
