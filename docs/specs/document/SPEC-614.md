# SPEC-614 — Perfis, classificação e piloto documental

```yaml
{
  "id": "SPEC-614",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-114.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/adr/ADR-115.md",
    "docs/adr/ADR-116.md",
    "docs/adr/ADR-117.md",
    "docs/adr/ADR-118.md",
    "docs/adr/ADR-119.md",
    "docs/adr/ADR-120.md",
    "docs/ai/PROFILES.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "database",
    "security",
    "async"
  ],
  "tarefas": {
    "TASK-0614": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-114",
    "ADR-115",
    "ADR-116",
    "ADR-117",
    "ADR-118",
    "ADR-119",
    "ADR-120"
  ],
  "requisitos": {
    "FR-001": "ADR-114 · Quando a classificação documental for incerta, manter o original disponível para visualização e permitir a revisão manual do tipo por quem tiver autorização. Aplicar um perfil genérico provisório versionado para extração de texto, OCR quando necessário e busca textual. Sinalizar a classificação pendente nos resultados e preservar a localização dos trechos no original.",
    "FR-002": "ADR-115 · Documents aceita automaticamente um tipo documental somente quando a classificação atende ao limite de confiança do perfil por tipo, há evidências suficientes e legíveis para identificar o tipo e não há conflito relevante com outro tipo plausível. A administração configura e versiona esses critérios por tipo.",
    "FR-003": "ADR-116 · Quando um PDF reunir indícios de documentos independentes, Documents propõe intervalos de páginas e tipos para revisão humana. A pessoa autorizada pode ajustar limites, corrigir tipos, unir partes ou rejeitar a divisão. Mesmo com alta confiança na classificação, a divisão exige confirmação explícita.",
    "FR-004": "ADR-117 · Quando uma pessoa autorizada corrigir o tipo de um documento ou de uma parte de PDF, Documents aplica o perfil especializado correspondente e refaz as etapas afetadas direta ou indiretamente. Preservar o original e o histórico das execuções. A correção documental mantém os lançamentos financeiros intactos.",
    "FR-005": "ADR-118 · A ativação de uma versão de perfil documental vale para novos processamentos. Para o acervo existente, o sistema identifica o impacto e propõe lotes. A execução gradual exige aprovação administrativa explícita do plano. Ativar o perfil, por si só, não inicia o reprocessamento.",
    "FR-006": "ADR-119 · Em atualizações de grande impacto, iniciar o plano de reprocessamento aprovado com uma amostra representativa dos documentos afetados. A expansão automática aos demais lotes exige evidências suficientes e atendimento de todos os critérios obrigatórios do plano.",
    "FR-007": "ADR-120 · Durante o lote piloto, Documents mantém duas gerações identificáveis para os documentos da amostra. A geração vigente atende às consultas enquanto permanecer válida e autorizada. A geração em avaliação fica reservada aos testes de qualidade, desempenho e comparação com a vigente."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Busca textual provisória para documentos de tipo incerto.",
      "esperado": "Localizar uma apólice de tipo incerto por um termo do texto e conferir a indicação de pendência. Verificar que o trecho não alimenta respostas de RAG nem automações."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Classificação documental por confiança e evidências.",
      "esperado": "Usar uma apólice fictícia chamada “contrato.pdf”. Com evidências suficientes, pontuação adequada e ausência de conflito relevante, conferir que o nome isolado não determina o tipo."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Divisão sugerida de PDFs com revisão humana.",
      "esperado": "Em um PDF fictício com contrato nas páginas 1 a 5, nota fiscal na 6 e comprovante na 7, confirmar a divisão e verificar que a referência à nota abre a página 6 do original."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Reprocessamento seletivo após correção do tipo documental.",
      "esperado": "Corrigir uma parte de um PDF mantendo o OCR compatível. Conferir os novos campos, os trechos e suas páginas. Verificar que partes independentes continuam disponíveis."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Plano de atualização do acervo por impacto.",
      "esperado": "Ativar uma versão que altere apenas pesos de busca e conferir se os índices permanecem compatíveis. Verificar que nenhuma tarefa de reprocessamento do acervo começa antes da aprovação."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Lote piloto para atualizações documentais de grande impacto.",
      "esperado": "Atender aos critérios em um plano aprovado e conferir que somente os lotes previstos avançam, sem duplicação ao repetir a avaliação."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Isolamento dos resultados do piloto documental.",
      "esperado": "Usar um termo presente apenas na geração em avaliação. Conferir que as buscas e as respostas dos usuários não o revelam durante o piloto nem após resultado inconclusivo ou reprovado."
    }
  },
  "arquiteturas": [
    "ARQ-08.01",
    "ARQ-08.02",
    "ARQ-08.03",
    "ARQ-08.04",
    "ARQ-08.05",
    "ARQ-08.06",
    "ARQ-08.07"
  ]
}
```

## Objetivo e limites

Verificar as decisões de perfis, classificação e piloto documental. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-114 · Revogar o acesso durante o OCR. Verificar que resultados, prévias, filtros e contagens não revelam o documento ao usuário sem permissão.
- ADR-114 · Confirmar o tipo e repetir a entrega da tarefa provisória após a publicação definitiva. Conferir que a busca mantém uma única representação vigente e que as execuções continuam rastreáveis.
- ADR-115 · Manter a pontuação alta e testar separadamente texto ilegível, evidência insuficiente e sinais conflitantes. Conferir a pendência e a ausência de indexação semântica em cada caso.
- ADR-115 · Testar evidências coerentes com pontuação abaixo do limite. Conferir o encaminhamento à revisão e a rastreabilidade da decisão sem conteúdo privado nos registros.
- ADR-116 · Unir um anexo ao contrato antes de confirmar. Repetir a confirmação e conferir que não há partes ou resultados duplicados.
- ADR-116 · Substituir o arquivo ou revogar o acesso durante a revisão. Verificar que uma proposta antiga não pode ser aplicada e que resultados restritos permanecem indisponíveis.
- ADR-117 · A MD-14 permite que gerações da mesma versão documental referenciem trechos e vetores imutáveis com compatibilidade comprovada. Restringir o reaproveitamento ao mesmo workspace e cadastro. Preservar a origem e verificar referências e retenção antes do descarte.
- ADR-117 · Remover a informação necessária para determinar o impacto e conferir o reprocessamento integral do escopo autorizado.
- ADR-117 · Concluir uma tarefa antiga após uma segunda correção e verificar que o índice vigente permanece correto. Revogar o acesso durante a execução e conferir que a busca e o RAG não expõem dados restritos.
- ADR-118 · Alterar a segmentação, conferir os lotes propostos para trechos e vetores e preservar o OCR compatível. Pausar, retomar e repetir uma tarefa sem duplicar resultados.
- ADR-118 · Revogar o acesso a um documento durante um lote. Conferir que a execução respeita a revogação e que o painel administrativo não revela conteúdo privado.
- ADR-119 · Simular ganho de velocidade acompanhado de queda na precisão das citações além do limite. Conferir que o ganho não compensa a falha e que a expansão fica bloqueada.
- ADR-119 · Revogar o acesso a parte da amostra. Se a evidência restante for insuficiente, conferir a pausa e o aviso administrativo sem revelar os documentos restritos.
- ADR-120 · Revogar o acesso ou substituir o original entre avaliação e publicação. Conferir que a aprovação do piloto não libera resultados restritos ou superados.
- ADR-120 · Repetir uma publicação válida. Conferir que a busca retorna uma única representação vigente e que as citações apontam para a versão correta.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0614** — Revisar backend/src/finance/modules/document e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [ADR-114](../../adr/ADR-114.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [ADR-115](../../adr/ADR-115.md) · [ADR-116](../../adr/ADR-116.md) · [ADR-117](../../adr/ADR-117.md) · [ADR-118](../../adr/ADR-118.md) · [ADR-119](../../adr/ADR-119.md) · [ADR-120](../../adr/ADR-120.md) · [PROFILES](../../ai/PROFILES.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
