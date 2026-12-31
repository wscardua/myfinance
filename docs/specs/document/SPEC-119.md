# SPEC-119 — FEATURE-19 · LEITURA INTELIGENTE DE COMPROVANTES

```yaml
{
  "id": "SPEC-119",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.5",
  "fontes": [
    "docs/features/FEATURE-19.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-271.md",
    "docs/features/FEATURE-21.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/ux/16-comprovantes.md",
    "docs/features/PENDING.md",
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
    "TASK-0119": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-19",
    "Q12"
  ],
  "requisitos": {
    "FR-001": "Preservar revisão humana de comprovante.",
    "FR-002": "Q12 · Sugerir uma categoria para cada item identificado e agrupar os itens por categoria na prévia da compra. Permitir corrigir as sugestões ou usar uma categoria única. O motor financeiro verifica se a soma da divisão coincide com o total após descontos e acréscimos. Resolver leituras incertas que afetem a divisão antes de aplicá-la. Exigir confirmação e preservar uma única movimentação, inclusive quando já existir um lançamento correspondente.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Reprocessar campo corrigido com correspondência segura.",
      "esperado": "Correção permanece vigente e a nova extração fica distinguível."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 12 do refinamento funcional.",
      "esperado": "Agrupar arroz de R$ 30 e carne de R$ 80 em Alimentação. Somar Limpeza de R$ 10, Higiene pessoal de R$ 25 e Animais de estimação de R$ 55. Conferir quatro categorias e uma movimentação de R$ 200."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar leitura inteligente de comprovantes no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Preservar revisão humana de comprovante. Reprocessar campo corrigido com correspondência segura. Correção permanece vigente e a nova extração fica distinguível.

**Especificações complementares** · [SPEC-234](../contracts/SPEC-234.md) · [SPEC-416](../experience/SPEC-416.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Fotos, imagens e PDFs.
- OCR.
- Reconhecimento do tipo documental.
- Extração de datas, valores e fornecedores.
- Identificação de itens.
- Sugestão de lançamentos.
- Associação a transações existentes.
- Confirmação antes de registrar.
- Integração com gestão documental.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0119** — Conferir backend/src/finance/modules/document e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [FEATURE-19](../../features/FEATURE-19.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-271](../../adr/ADR-271.md) · [FEATURE-21](../../features/FEATURE-21.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [16-comprovantes](../../ux/16-comprovantes.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
