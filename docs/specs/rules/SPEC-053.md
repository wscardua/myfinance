# SPEC-053 — Inteligência artificial

```yaml
{
  "id": "SPEC-053",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/business-rules/03-inteligencia-artificial.md",
    "docs/business-rules/REVIEW.md",
    "docs/adr/ADR-020.md",
    "docs/adr/ADR-035.md",
    "docs/adr/ADR-037.md",
    "docs/adr/ADR-040.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-098.md",
    "docs/features/FEATURE-21.md",
    "docs/features/FEATURE-22.md",
    "docs/features/FEATURE-27.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security"
  ],
  "tarefas": {
    "TASK-0053": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "RN-03.01",
    "RN-03.02"
  ],
  "requisitos": {
    "FR-001": "RN-03.01 · Exigir simultaneamente pelo menos 80% do peso total e as três dimensões obrigatórias. Aplicar os pesos abaixo na primeira versão do método.",
    "FR-002": "RN-03.02 · Atualizar mensalmente com os três últimos meses completos no fuso financeiro do workspace. Usar dados observados e autorizados. O corte corresponde ao fim do último mês completo. Para equilíbrio e poupança, usar receitas e despesas por competência. Para as demais razões de renda, usar as receitas reconhecidas na janela. Excluir transferências próprias, entradas de empréstimos, previsões e simulações. Contar cada obrigação uma vez, inclusive quando agrupada em fatura.",
    "FR-003": "A classificação considera evidências autorizadas. Revalidar propostas no servidor e exigir confirmação dos itens selecionados antes de mudanças financeiras.",
    "FR-004": "O assistente é opcional na configuração inicial. Manter a alternativa manual e revalidar o acesso às fontes das memórias, inclusive em segundo plano.",
    "FR-005": "Conforme a questão 14, o motor financeiro calcula o índice informativo de 0 a 100. Analytics fornece indicadores e histórico. A IA pode explicar a nota, que permanece disponível sem IA externa e não se destina à avaliação de crédito. Separar resultados observados e simulados."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Remover dimensão obrigatória mantendo cobertura mínima.",
      "esperado": "Índice geral indisponível, sem imputar zero."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Adicionar lançamento do mês em curso.",
      "esperado": "Não muda o cálculo dos três meses completos anteriores."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, a classificação considera evidências autorizadas. Revalidar propostas no servidor e exigir confirmação dos itens selecionados antes de mudanças financeiras. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, o assistente é opcional na configuração inicial. Manter a alternativa manual e revalidar o acesso às fontes das memórias, inclusive em segundo plano. Na perda de permissão, não expor o recurso nem seus derivados privados."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Repetir o caso do bloco com e sem acesso ao recurso afetado.",
      "esperado": "No caso autorizado, conforme a questão 14, o motor financeiro calcula o índice informativo de 0 a 100. Analytics fornece indicadores e histórico. A IA pode explicar a nota, que permanece disponível sem IA externa e não se destina à avaliação de crédito. Separar resultados observados e simulados. Na perda de permissão, não expor o recurso nem seus derivados privados."
    }
  }
}
```

## Objetivo e limites

Aplicar as regras do bloco em todos os casos de uso que alterem o resultado.

## Fluxo e invariantes

### RN-03.01 · Índice de saúde financeira

Exigir simultaneamente pelo menos 80% do peso total e as três dimensões obrigatórias. Aplicar os pesos abaixo na primeira versão do método.

| Dimensão | Peso | Obrigatória |
|---|---:|---|
| Equilíbrio entre receitas e despesas | 25% | Sim |
| Comprometimento da renda | 20% | Sim |
| Regularidade dos pagamentos | 15% | Sim |
| Reservas | 15% | Não |
| Capacidade de poupança | 15% | Não |
| Endividamento | 10% | Não |

Somar os produtos de cada nota válida de 0 a 100 pelo respectivo peso e dividir pela soma dos pesos válidos. Calcular com precisão decimal e arredondar apenas a apresentação conforme o [ADR-037](../../adr/ADR-037.md). Mostrar cobertura, período, versão, contribuições e limitações. Com cobertura insuficiente ou dimensão obrigatória ausente, mostrar apenas os indicadores válidos. Distinguir ausência de dados de valor zero comprovado.

Revalidar as permissões das fontes e dos derivados conforme [REV-03, REV-04 e REV-07](../../architecture/REVIEW.md). Comparar períodos equivalentes apenas com a mesma versão, composição e escopo autorizado. A RN-03.02 define a conversão dos indicadores em notas individuais. Os pesos aprovados são parâmetros do produto sem validação empírica. O assistente pode explicar a nota e sugerir melhorias, sem alterar a pontuação.

**Exemplo de verificação.** Sem endividamento informado, a cobertura é de 90% se as outras cinco dimensões forem válidas. Com notas de 100, 70, 100, 60 e 80 na ordem da tabela, a média é 7.500 ÷ 90, aproximadamente 83,33. Se faltar apenas regularidade, a cobertura de 85% não basta porque essa dimensão é obrigatória.

Se faltarem apenas reservas e endividamento, as três dimensões obrigatórias estarão presentes, mas a cobertura de 75% impede a nota geral. Se a nota de uma dimensão válida for zero, manter seu peso no denominador.

### RN-03.02 · Cálculo das seis notas individuais

Atualizar mensalmente com os três últimos meses completos no fuso financeiro do workspace. Usar dados observados e autorizados. O corte corresponde ao fim do último mês completo. Para equilíbrio e poupança, usar receitas e despesas por [competência](../../adr/ADR-020.md). Para as demais razões de renda, usar as receitas reconhecidas na janela. Excluir transferências próprias, entradas de empréstimos, previsões e simulações. Contar cada obrigação uma vez, inclusive quando agrupada em fatura.

| Dimensão | Cálculo aprovado de 0 a 100 |
|---|---|
| Equilíbrio | Percentual dos meses em que as receitas cobriram as despesas. |
| Comprometimento | 100 × (1 − valor dos compromissos a pagar com vencimento na janela ÷ receita da janela). Incluir os já pagos. |
| Regularidade | Percentual das obrigações vencidas na janela integralmente pagas até o vencimento. Pagamento parcial no prazo não conta como quitação. |
| Reservas | 100 × saldo de [reservas](../../adr/ADR-040.md) no corte dividido por três vezes a despesa média mensal. |
| Poupança | 100 × (receita − despesa) da janela dividido por 20% da receita da janela. |
| Endividamento | 100 × (1 − principal de dívidas em aberto no corte ÷ doze vezes a receita média mensal). |

Limitar cada resultado ao intervalo de 0 a 100 antes da ponderação. Usar a mesma moeda de avaliação e os [critérios de consolidação](../../adr/ADR-035.md). Se a base necessária estiver incompleta, faltar conversão ou o denominador não for positivo, indicar a dimensão como indisponível. Sem obrigações vencendo na janela, a regularidade fica indisponível e a RN-03.01 impede o índice geral. Distinguir dívida comprovadamente inexistente de saldo desconhecido.

**Exemplo de verificação.** Com dois meses sem déficit em três e nove obrigações pagas em dia entre dez, equilíbrio e regularidade recebem respectivamente 66,67 e 90 na apresentação. Se as receitas somarem R$ 15.000 e as despesas R$ 13.500, a margem de 10% gera 50 pontos em poupança.

No mesmo exemplo, R$ 6.000 em compromissos com vencimento na janela geram 60 pontos. Reservas de R$ 6.750 cobrem metade dos R$ 13.500 e geram 50 pontos. Com R$ 12.000 de principal em aberto e receita média mensal de R$ 5.000, a nota de endividamento é 80. A cobertura é de 100% e a nota geral é 65,17 na apresentação, sem arredondar o equilíbrio antes da ponderação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0053** — Adicionar testes de domínio antes de integrar a regra ao transporte. Verificar a revisão dos consumidores indicados nas fontes.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [03-inteligencia-artificial](../../business-rules/03-inteligencia-artificial.md) · [REVIEW](../../business-rules/REVIEW.md) · [ADR-020](../../adr/ADR-020.md) · [ADR-035](../../adr/ADR-035.md) · [ADR-037](../../adr/ADR-037.md) · [ADR-040](../../adr/ADR-040.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-098](../../adr/ADR-098.md) · [FEATURE-21](../../features/FEATURE-21.md) · [FEATURE-22](../../features/FEATURE-22.md) · [FEATURE-27](../../features/FEATURE-27.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
