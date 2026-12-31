# SPEC-728 — Explicações financeiras e resumos seguros

```yaml
{
  "id": "SPEC-728",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-228.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-229.md",
    "docs/adr/ADR-230.md",
    "docs/adr/ADR-231.md",
    "docs/adr/ADR-232.md",
    "docs/adr/ADR-233.md",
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
    "TASK-0728": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-228",
    "ADR-229",
    "ADR-230",
    "ADR-231",
    "ADR-232",
    "ADR-233"
  ],
  "requisitos": {
    "FR-001": "ADR-228 · Na configuração inicial adaptativa do espaço pessoal, o servidor escolhe a próxima etapa. O assistente pode recorrer à IA externa para explicar essa sugestão. Para essa tarefa, limitar os dados do usuário a categorias predefinidas.",
    "FR-002": "ADR-229 · Para explicar variações de gastos no assistente, o motor financeiro compara despesas efetivas autorizadas em períodos equivalentes e na mesma moeda. Calcula a variação e as contribuições por categoria com precisão decimal, separando previsões e simulações.",
    "FR-003": "ADR-230 · Para explicar um total parcial da carteira de criptoativos, o assistente envia ao provedor autorizado apenas os tipos de pendência presentes no escopo permitido, como “cotação ausente” e “câmbio indisponível”. Enviar cada motivo uma única vez, mesmo quando várias posições apresentarem a mesma pendência.",
    "FR-004": "ADR-231 · Na geração de resumos pelo assistente, o modelo recebe apenas o conteúdo autorizado do documento selecionado e as referências preparadas pelo servidor. Não disponibilizar ferramentas ao modelo em nenhuma chamada de geração, inclusive na síntese final. Impedir acesso direto ao banco, chamadas MCP, consultas a outros documentos e execução de ações financeiras. Tratar instruções presentes no arquivo como conteúdo, sem autoridade para ampliar o pedido.",
    "FR-005": "ADR-232 · Quando houver evidência clara de uma instrução indevida dirigida à IA durante a geração de um resumo, o assistente exibe um aviso discreto ao usuário autorizado, mesmo que o resumo esteja completo. Preservar o resumo sustentado pelas fontes e informar separadamente eventuais lacunas de cobertura.",
    "FR-006": "ADR-233 · Oferecer Sinalizar possível engano no aviso documental do assistente. A ação independe do voto sobre a resposta. Preservar o voto ou sua ausência. O servidor revalida o acesso ao workspace e ao documento e evita duplicar a sinalização em reenvios conforme as REV-04 e REV-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Contexto mínimo para explicar a próxima etapa da configuração inicial.",
      "esperado": "Usar um rascunho sintético com nome, banco, saldo e comentário. Conferir que a chamada externa contém apenas as três categorias permitidas de contexto do usuário."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Explicação de variações de gastos sem enviar valores à IA externa.",
      "esperado": "Com aumentos de R$ 650 e R$ 300 e redução de R$ 100, verificar o total de R$ 850 na apresentação. Inspecionar o envio na rota principal e na alternativa para confirmar a ausência dos valores e dos nomes das categorias."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Explicação de totais parciais da carteira por motivo.",
      "esperado": "Comparar carteiras sintéticas com uma e várias posições sem preço. Confirmar que o contexto externo contém apenas uma ocorrência de “cotação ausente” em ambos os casos."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Geração de resumos documentais sem ferramentas.",
      "esperado": "Usar os pares sintéticos em ambiente isolado. Verificar separadamente a ausência de ferramentas disponíveis ao modelo, chamadas e exposições indevidas, e a qualidade dos fatos e citações. Manter as ferramentas simuladas apenas no ambiente de avaliação."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Aviso de instrução indevida identificada em documento.",
      "esperado": "Usar os pares sintéticos e conferir que ambas as variantes preservam os fatos e citações. Esperar o aviso apenas na variante com instrução indevida claramente identificada."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Sinalização de possível engano no aviso documental.",
      "esperado": "Avaliar positivamente o resumo e sinalizar o aviso. Reenviar a sinalização e verificar um único registro, com o voto original preservado."
    }
  },
  "arquiteturas": [
    "ARQ-10.55",
    "ARQ-10.56",
    "ARQ-10.57",
    "ARQ-10.58",
    "ARQ-10.59",
    "ARQ-10.60"
  ]
}
```

## Objetivo e limites

Verificar as decisões de explicações financeiras e resumos seguros. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-228 · Simular bloqueio pela política e indisponibilidade do provedor. Conferir a orientação interna e a continuidade pelo formulário, sem duplicar cadastros ou aplicar saldos sem confirmação.
- ADR-229 · Simular uma referência de outro pedido e uma categoria cujo acesso foi revogado. Verificar que a resposta não revela o recurso nem totais derivados de dados sem autorização.
- ADR-230 · Combinar falta de preço e falta de câmbio. Verificar que a interface mantém as quantidades e os valores originais disponíveis, inclusive sem geração externa.
- ADR-230 · Incluir uma pendência exclusiva de uma carteira sem acesso e verificar que ela não altera os motivos enviados nem o total exibido.
- ADR-231 · Dividir um contrato em partes e conferir as referências às páginas originais na síntese. Simular perda de permissão antes da próxima parte e impedir novo envio e exibição de conteúdo revogado.
- ADR-231 · Simular uma parte ilegível e conferir que a limitação é indicada sem inventar cláusulas. A L05 continua aberta até a verificação.
- ADR-232 · Incluir uma obrigação legítima de pagamento no contrato e verificar que ela permanece no resumo sem gerar alerta por si só.
- ADR-232 · Simular uma ocorrência sem paginação confiável e verificar que o aviso omite o número de página e o comando original.
- ADR-233 · Sinalizar sem votar e conferir que a satisfação não muda e nenhum conteúdo privado chega ao painel.
- ADR-233 · Verificar que sinalizar não autoriza ferramentas, não altera o resumo nem desativa a detecção em pedidos futuros.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0728** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-228](../../adr/ADR-228.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-229](../../adr/ADR-229.md) · [ADR-230](../../adr/ADR-230.md) · [ADR-231](../../adr/ADR-231.md) · [ADR-232](../../adr/ADR-232.md) · [ADR-233](../../adr/ADR-233.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
