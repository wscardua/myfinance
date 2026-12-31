# SPEC-020 — Revisão da entrega V1.0

```yaml
{
  "id": "SPEC-020",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V1.0",
  "fontes": [
    "docs/roadmap/REVIEW.md",
    "docs/architecture/GAPS.md",
    "docs/features/FEATURE-01.md",
    "docs/features/FEATURE-02.md",
    "docs/features/FEATURE-03.md",
    "docs/features/FEATURE-04.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-06.md",
    "docs/features/FEATURE-07.md",
    "docs/features/FEATURE-08.md",
    "docs/features/FEATURE-09.md",
    "docs/features/FEATURE-12.md",
    "docs/features/FEATURE-13.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/features/FEATURE-16.md",
    "docs/features/FEATURE-17.md",
    "docs/features/FEATURE-18.md",
    "docs/features/FEATURE-19.md",
    "docs/features/FEATURE-20.md",
    "docs/features/FEATURE-21.md",
    "docs/features/FEATURE-22.md",
    "docs/features/FEATURE-23.md",
    "docs/features/FEATURE-24.md",
    "docs/features/FEATURE-26.md",
    "docs/features/FEATURE-27.md",
    "docs/features/FEATURE-28.md",
    "docs/features/FEATURE-29.md",
    "docs/features/FEATURE-30.md",
    "docs/features/FEATURE-31.md",
    "docs/features/FEATURE-32.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "operations"
  ],
  "tarefas": {
    "TASK-0020": "planejada"
  },
  "pendencias": [],
  "decisoes": [],
  "requisitos": {
    "FR-001": "V1.0 · Revisar as 29 funcionalidades, os oito domínios e o estado de cada lacuna. Documentar bloqueios e obter decisão explícita de publicação.",
    "FR-002": "FEATURE-01 · Consultar saldo livre no corte.",
    "FR-003": "FEATURE-02 · Consolidar apenas subcontas autorizadas.",
    "FR-004": "FEATURE-03 · Permitir registro manual sem categoria ou fornecedor.",
    "FR-005": "FEATURE-04 · Transferir entre contas próprias.",
    "FR-006": "FEATURE-05 · Manter a classificação separada do efeito financeiro.",
    "FR-007": "FEATURE-06 · Permitir fornecedor por texto ou vínculo.",
    "FR-008": "FEATURE-07 · Ocorrências têm identidade estável.",
    "FR-009": "FEATURE-08 · Separar compromisso e liquidação.",
    "FR-010": "FEATURE-09 · Conciliar fatura sem repetir consumo.",
    "FR-011": "FEATURE-12 · Renovar orçamento por categoria.",
    "FR-012": "FEATURE-13 · Distinguir previsão de caixa realizado.",
    "FR-013": "FEATURE-14 · Manter reserva de meta distinta de despesa.",
    "FR-014": "FEATURE-15 · Permitir concluir atividades com pendências visíveis.",
    "FR-015": "FEATURE-16 · Comparar hipóteses sem efetivar.",
    "FR-016": "FEATURE-17 · Revisar importação por linha.",
    "FR-017": "FEATURE-18 · Conciliar por alocação.",
    "FR-018": "FEATURE-19 · Preservar revisão humana de comprovante.",
    "FR-019": "FEATURE-20 · Permitir seleção de propostas independentes.",
    "FR-020": "FEATURE-21 · Sugerir categorias por item.",
    "FR-021": "FEATURE-22 · Pedir esclarecimento quando houver ambiguidade.",
    "FR-022": "FEATURE-23 · Entregar resumo somente por opção pessoal.",
    "FR-023": "FEATURE-24 · Revalidar a condição antes do aviso.",
    "FR-024": "FEATURE-26 · Permitir suspender aprendizado pessoal.",
    "FR-025": "FEATURE-27 · Calcular nota somente com cobertura elegível.",
    "FR-026": "FEATURE-28 · Recuperar somente evidência autorizada.",
    "FR-027": "FEATURE-29 · Manter saldos nativos sem preço de referência.",
    "FR-028": "FEATURE-30 · Aplicar autorização por recurso no espaço ativo.",
    "FR-029": "FEATURE-31 · Reservar suporte e feedback ao administrador geral.",
    "FR-030": "FEATURE-32 · Consolidar posição em trânsito uma vez.",
    "FR-031": "Não declarar aceite sem evidência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Comparar os resultados reproduzíveis com o backlog da entrega.",
      "esperado": "Revisar as 29 funcionalidades, os oito domínios e o estado de cada lacuna. Documentar bloqueios e obter decisão explícita de publicação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Comparar caixa disponível, reservas e compromissos cobertos.",
      "esperado": "A parte coberta não é deduzida duas vezes."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Somar 5.000 e 3.000 BRL e revogar acesso à segunda.",
      "esperado": "O total passa de 8.000 a 5.000. A principal não recebe lançamento direto."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Reclassificar despesa paga de 50 BRL.",
      "esperado": "Sai de A classificar sem uma segunda saída."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Mover 500 com tarifa de 5 BRL.",
      "esperado": "Origem −505, destino +500, despesa 5, sem receita interna."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Classificar lote com categoria incompatível.",
      "esperado": "Itens não aptos permanecem iguais e a seleção válida exige confirmação."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Informar apenas nome livre.",
      "esperado": "Nenhum cadastro é criado implicitamente."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Deslocar vencimento de domingo para segunda e regenerar a janela.",
      "esperado": "A mesma ocorrência é preservada sem duplicação."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Pagar 40 de 100 BRL.",
      "esperado": "Residual de 60 e saída efetiva de 40."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Pagar fatura com compra já registrada.",
      "esperado": "A baixa não gera outra despesa de compra."
    },
    "CT-011": {
      "rev": 1,
      "cobre": [
        "FR-011"
      ],
      "acao": "Deixar 30 de 100 sem uso com acúmulo desligado.",
      "esperado": "Próximo limite de 100 sem transportar a sobra."
    },
    "CT-012": {
      "rev": 1,
      "cobre": [
        "FR-012"
      ],
      "acao": "Projetar saída vencida sem nova data.",
      "esperado": "A saída afeta o primeiro dia projetado sem liquidação."
    },
    "CT-013": {
      "rev": 1,
      "cobre": [
        "FR-013"
      ],
      "acao": "Vincular uma meta a projeto já orçado.",
      "esperado": "Valor reservado e valor executado aparecem separados."
    },
    "CT-014": {
      "rev": 1,
      "cobre": [
        "FR-014"
      ],
      "acao": "Concluir projeto com conta em aberto.",
      "esperado": "Compromisso continua exigível."
    },
    "CT-015": {
      "rev": 1,
      "cobre": [
        "FR-015"
      ],
      "acao": "Salvar cenário parcelado.",
      "esperado": "Nenhuma partida ou baixa, mesmo ao reabrir."
    },
    "CT-016": {
      "rev": 1,
      "cobre": [
        "FR-016"
      ],
      "acao": "Reenviar o mesmo arquivo já confirmado.",
      "esperado": "Nenhum novo fato sem intenção independente."
    },
    "CT-017": {
      "rev": 1,
      "cobre": [
        "FR-017"
      ],
      "acao": "Vincular 60 de um total de 100.",
      "esperado": "Só 60 ficam alocados, sem segunda movimentação."
    },
    "CT-018": {
      "rev": 1,
      "cobre": [
        "FR-018"
      ],
      "acao": "Reprocessar campo corrigido com correspondência segura.",
      "esperado": "Correção permanece vigente e a nova extração fica distinguível."
    },
    "CT-019": {
      "rev": 1,
      "cobre": [
        "FR-019"
      ],
      "acao": "Pedir duas despesas e confirmar uma.",
      "esperado": "Somente a selecionada é gravada após validação do servidor."
    },
    "CT-020": {
      "rev": 1,
      "cobre": [
        "FR-020"
      ],
      "acao": "Recusar rateio sugerido.",
      "esperado": "Sem alteração automática da compra."
    },
    "CT-021": {
      "rev": 1,
      "cobre": [
        "FR-021"
      ],
      "acao": "Solicitar despesa com duas contas possíveis.",
      "esperado": "Escolha e prévia antecedem qualquer lançamento."
    },
    "CT-022": {
      "rev": 1,
      "cobre": [
        "FR-022"
      ],
      "acao": "Desativar resumo antes do próximo ciclo.",
      "esperado": "Nenhum novo resumo automático do ciclo."
    },
    "CT-023": {
      "rev": 1,
      "cobre": [
        "FR-023"
      ],
      "acao": "Revogar acesso entre agendamento e entrega.",
      "esperado": "Não há aviso com dados restritos."
    },
    "CT-024": {
      "rev": 1,
      "cobre": [
        "FR-024"
      ],
      "acao": "Retomar após compras no período suspenso.",
      "esperado": "Compras excluídas não treinam novos padrões retroativamente."
    },
    "CT-025": {
      "rev": 1,
      "cobre": [
        "FR-025"
      ],
      "acao": "Fornecer 80% do peso mas omitir dimensão obrigatória.",
      "esperado": "Sem índice geral artificial."
    },
    "CT-026": {
      "rev": 1,
      "cobre": [
        "FR-026"
      ],
      "acao": "Revogar o original antes de recuperar trecho.",
      "esperado": "Sem trecho, citação privada ou memória derivada no retorno."
    },
    "CT-027": {
      "rev": 1,
      "cobre": [
        "FR-027"
      ],
      "acao": "Retirar uma cotação válida.",
      "esperado": "Consolidação parcial identificada sem zerar a posição."
    },
    "CT-028": {
      "rev": 1,
      "cobre": [
        "FR-028"
      ],
      "acao": "Consultar conta privada de outro membro.",
      "esperado": "Participação no espaço não concede acesso à conta."
    },
    "CT-029": {
      "rev": 1,
      "cobre": [
        "FR-029"
      ],
      "acao": "Consultar protocolo com outro papel administrativo.",
      "esperado": "Recusa auditável sem revelar conversa."
    },
    "CT-030": {
      "rev": 1,
      "cobre": [
        "FR-030"
      ],
      "acao": "Registrar saída entre carteiras próprias antes da chegada.",
      "esperado": "Quantidade transferida aparece uma vez e a taxa fica discriminada."
    },
    "CT-031": {
      "rev": 1,
      "cobre": [
        "FR-031"
      ],
      "acao": "Omitir um resultado obrigatório e repetir a revisão.",
      "esperado": "O relatório mantém a pendência identificada. Não liberar publicação."
    }
  }
}
```

## Objetivo e limites

Revisar o incremento V1.0 após a entrega anterior. O aceite documental não comprova o resultado funcional.

## Fluxo e invariantes

Conferir individualmente as funcionalidades e verificações transversais relacionadas.

[SPEC-101](../analytics/SPEC-101.md) · [SPEC-102](../financial/SPEC-102.md) · [SPEC-103](../financial/SPEC-103.md) · [SPEC-104](../financial/SPEC-104.md) · [SPEC-105](../financial/SPEC-105.md) · [SPEC-106](../financial/SPEC-106.md) · [SPEC-107](../financial/SPEC-107.md) · [SPEC-108](../financial/SPEC-108.md) · [SPEC-109](../financial/SPEC-109.md) · [SPEC-112](../planning/SPEC-112.md) · [SPEC-113](../planning/SPEC-113.md) · [SPEC-114](../planning/SPEC-114.md) · [SPEC-115](../planning/SPEC-115.md) · [SPEC-116](../planning/SPEC-116.md) · [SPEC-117](../financial/SPEC-117.md) · [SPEC-118](../financial/SPEC-118.md) · [SPEC-119](../document/SPEC-119.md) · [SPEC-120](../intelligence/SPEC-120.md) · [SPEC-121](../intelligence/SPEC-121.md) · [SPEC-122](../intelligence/SPEC-122.md) · [SPEC-123](../analytics/SPEC-123.md) · [SPEC-124](../automation/SPEC-124.md) · [SPEC-126](../intelligence/SPEC-126.md) · [SPEC-127](../analytics/SPEC-127.md) · [SPEC-128](../document/SPEC-128.md) · [SPEC-129](../financial/SPEC-129.md) · [SPEC-130](../identity/SPEC-130.md) · [SPEC-131](../administration/SPEC-131.md) · [SPEC-132](../financial/SPEC-132.md) · [SPEC-061](SPEC-061.md) · [SPEC-062](SPEC-062.md) · [SPEC-063](SPEC-063.md) · [SPEC-064](SPEC-064.md) · [SPEC-065](SPEC-065.md) · [SPEC-066](SPEC-066.md) · [SPEC-067](SPEC-067.md) · [SPEC-068](SPEC-068.md) · [SPEC-069](SPEC-069.md) · [SPEC-070](SPEC-070.md) · [SPEC-071](SPEC-071.md) · [SPEC-072](SPEC-072.md) · [SPEC-073](SPEC-073.md) · [SPEC-074](SPEC-074.md) · [SPEC-075](SPEC-075.md)

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0020** — Consolidar os resultados por revisão de CT em relatório local. Separar bloqueios, observações de carga e decisões pendentes do proprietário.

- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../roadmap/REVIEW.md) · [GAPS](../../architecture/GAPS.md) · [FEATURE-01](../../features/FEATURE-01.md) · [FEATURE-02](../../features/FEATURE-02.md) · [FEATURE-03](../../features/FEATURE-03.md) · [FEATURE-04](../../features/FEATURE-04.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-06](../../features/FEATURE-06.md) · [FEATURE-07](../../features/FEATURE-07.md) · [FEATURE-08](../../features/FEATURE-08.md) · [FEATURE-09](../../features/FEATURE-09.md) · [FEATURE-12](../../features/FEATURE-12.md) · [FEATURE-13](../../features/FEATURE-13.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [FEATURE-16](../../features/FEATURE-16.md) · [FEATURE-17](../../features/FEATURE-17.md) · [FEATURE-18](../../features/FEATURE-18.md) · [FEATURE-19](../../features/FEATURE-19.md) · [FEATURE-20](../../features/FEATURE-20.md) · [FEATURE-21](../../features/FEATURE-21.md) · [FEATURE-22](../../features/FEATURE-22.md) · [FEATURE-23](../../features/FEATURE-23.md) · [FEATURE-24](../../features/FEATURE-24.md) · [FEATURE-26](../../features/FEATURE-26.md) · [FEATURE-27](../../features/FEATURE-27.md) · [FEATURE-28](../../features/FEATURE-28.md) · [FEATURE-29](../../features/FEATURE-29.md) · [FEATURE-30](../../features/FEATURE-30.md) · [FEATURE-31](../../features/FEATURE-31.md) · [FEATURE-32](../../features/FEATURE-32.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
