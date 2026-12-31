# SPEC-566 — Privacidade e continuidade manual

```yaml
{
  "id": "SPEC-566",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-066.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/adr/ADR-067.md",
    "docs/adr/ADR-068.md",
    "docs/adr/ADR-069.md",
    "docs/adr/ADR-070.md",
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
    "TASK-0566": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-066",
    "ADR-067",
    "ADR-068",
    "ADR-069",
    "ADR-070"
  ],
  "requisitos": {
    "FR-001": "ADR-066 · O assistente financeiro preserva os dados válidos do pedido e pergunta apenas pelo que falta ou precisa ser esclarecido. Quando houver poucas opções autorizadas e distinguíveis, apresentar uma lista curta e aceitar também respostas em linguagem natural. Se houver muitas opções ou não for possível distingui-las com segurança, solicitar um detalhe adicional em texto livre.",
    "FR-002": "ADR-067 · O servidor aplica uma matriz comum e versionada antes de cada chamada. Para cada funcionalidade, finalidade da etapa, ferramenta aplicável e destino, a matriz indica categorias permitidas, transformações obrigatórias e proibições. As permissões atuais do usuário no workspace e sobre cada recurso limitam o conjunto permitido, conforme a REV-04.",
    "FR-003": "ADR-068 · O servidor pode reutilizar uma referência temporária nas etapas autorizadas de um mesmo pedido, inclusive durante um esclarecimento. A associação com o recurso permanece no servidor e fica fora dos registros de auditoria, conforme a matriz de privacidade.",
    "FR-004": "ADR-069 · Quando a geração ficar indisponível, atingir um limite de execução ou não conseguir interpretar dados adicionais, indicar o que ficou pendente e oferecer a continuação manual. Preservar o atendimento determinístico se a intenção e os parâmetros já estiverem claros.",
    "FR-005": "ADR-070 · Quando o usuário aceita continuar manualmente, o servidor registra a transição e encerra a participação das chamadas anteriores de IA no pedido. A simples oferta do formulário não caracteriza aceite."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Esclarecimento guiado de pedidos ambíguos.",
      "esperado": "Para uma compra de R$ 187,53 com dois cartões autorizados, aceitar a seleção de Black ou o texto “usei o Black”. Preservar valor e descrição. Exibir a prévia sem lançar a despesa."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Matriz de privacidade por tarefa, ferramenta e provedor.",
      "esperado": "Estes exemplos orientam a elaboração da matriz. A lista de campos ainda depende de validação."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Referências temporárias por pedido.",
      "esperado": "Escolher o cartão e depois informar dez parcelas no mesmo pedido. Aceitar a referência ainda válida e preparar a prévia sem lançar a despesa."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Continuidade manual de pedidos incompletos.",
      "esperado": "Interromper a geração após validar uma compra de R$ 3.000 e o cartão. Se faltarem apenas as parcelas, pedir a quantidade e permitir revisar a prévia sem nova inferência."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Descarte de respostas tardias após a transição manual.",
      "esperado": "Aceitar a continuação manual e receber uma sugestão de doze parcelas antes de digitar. Manter o campo vazio. Se o usuário já informou dez, preservar dez."
    }
  },
  "arquiteturas": [
    "ARQ-06.11",
    "ARQ-06.12",
    "ARQ-06.13",
    "ARQ-06.14",
    "ARQ-06.15"
  ]
}
```

## Objetivo e limites

Verificar as decisões de privacidade e continuidade manual. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-066 · Se a conta escolhida perder autorização durante a conversa, recusar o uso da seleção anterior. Não revelar outras contas privadas.
- ADR-066 · Em uma compra parcelada, solicitar cartão e número de parcelas se ambos faltarem. Corrigir a quantidade antes de confirmar deve atualizar a prévia. Cancelar encerra a preparação sem efeito financeiro.
- ADR-067 · Bloquear credenciais, tokens de acesso, chaves privadas, frases de recuperação, números completos de cartões e dados de outro workspace. Testar também mensagens e documentos que contenham esses dados.
- ADR-067 · Bloquear por padrão CPF, documentos de identidade e extratos integrais. Omitir nomes dispensáveis. Limitar valores, categorias, históricos e memórias ao necessário e autorizado.
- ADR-067 · Para explicar a variação de alimentação de R$ 1.200 para R$ 1.650, o motor financeiro calcula o aumento de 37,5%. O ADR-229 substitui o exemplo anterior de envio de totais. Verificar que a IA externa recebe apenas direção da variação, ordem de contribuição e referências temporárias. O servidor apresenta os nomes e números autorizados.
- ADR-067 · Simular uma troca para um provedor que proíba os trechos usados na primeira rota. Verificar que ele não recebe esses trechos e que a auditoria registra a decisão sem copiar o conteúdo.
- ADR-068 · Recusar a mesma referência em outro pedido da conversa, após o cancelamento ou após a perda de acesso ao cartão.
- ADR-068 · Trocar de provedor durante o esclarecimento. Verificar que a referência anterior não é enviada ao novo destino e que uma política incompatível bloqueia o envio.
- ADR-069 · Revogar o acesso ao cartão antes de abrir o formulário. Ocultar a seleção e os campos que dependem dela. Preservar apenas os demais dados autorizados.
- ADR-069 · Verificar que cancelar não altera saldos e que repetir a confirmação da mesma versão produz um único lançamento. A L01 permanece aberta até a verificação.
- ADR-070 · Entregar a resposta após confirmação, cancelamento ou novo pedido de ajuda. Verificar que nenhuma ferramenta é acionada e nenhuma prévia é criada pela chamada anterior.
- ADR-070 · Reentregar a mesma evidência de consumo. Verificar que a tentativa é contabilizada uma única vez. Manter a pendência se a evidência for insuficiente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0566** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-066](../../adr/ADR-066.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ADR-067](../../adr/ADR-067.md) · [ADR-068](../../adr/ADR-068.md) · [ADR-069](../../adr/ADR-069.md) · [ADR-070](../../adr/ADR-070.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
