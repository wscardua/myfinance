# SPEC-128 — FEATURE-28 · GESTÃO DOCUMENTAL INTELIGENTE COM RAG

```yaml
{
  "id": "SPEC-128",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.5",
  "fontes": [
    "docs/features/FEATURE-28.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/adr/ADR-079.md",
    "docs/adr/ADR-080.md",
    "docs/adr/ADR-081.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-114.md",
    "docs/adr/ADR-115.md",
    "docs/adr/ADR-116.md",
    "docs/adr/ADR-117.md",
    "docs/adr/ADR-118.md",
    "docs/adr/ADR-119.md",
    "docs/adr/ADR-120.md",
    "docs/adr/ADR-121.md",
    "docs/adr/ADR-122.md",
    "docs/adr/ADR-123.md",
    "docs/adr/ADR-124.md",
    "docs/adr/ADR-125.md",
    "docs/adr/ADR-126.md",
    "docs/adr/ADR-127.md",
    "docs/adr/ADR-128.md",
    "docs/adr/ADR-129.md",
    "docs/adr/ADR-130.md",
    "docs/adr/ADR-131.md",
    "docs/adr/ADR-132.md",
    "docs/adr/ADR-133.md",
    "docs/adr/ADR-134.md",
    "docs/adr/ADR-135.md",
    "docs/adr/ADR-136.md",
    "docs/adr/ADR-137.md",
    "docs/adr/ADR-138.md",
    "docs/adr/ADR-139.md",
    "docs/adr/ADR-140.md",
    "docs/adr/ADR-141.md",
    "docs/adr/ADR-142.md",
    "docs/adr/ADR-143.md",
    "docs/adr/ADR-160.md",
    "docs/adr/ADR-161.md",
    "docs/adr/ADR-162.md",
    "docs/adr/ADR-174.md",
    "docs/adr/ADR-175.md",
    "docs/adr/ADR-192.md",
    "docs/adr/ADR-202.md",
    "docs/adr/ADR-203.md",
    "docs/adr/ADR-204.md",
    "docs/adr/ADR-205.md",
    "docs/adr/ADR-207.md",
    "docs/adr/ADR-231.md",
    "docs/adr/ADR-232.md",
    "docs/adr/ADR-233.md",
    "docs/adr/ADR-258.md",
    "docs/adr/ADR-270.md",
    "docs/adr/ADR-271.md",
    "docs/adr/ADR-272.md",
    "docs/features/FEATURE-24.md",
    "docs/data-model/13-metadados.md",
    "docs/data-model/14-geracoes.md",
    "docs/contracts/14-envios.md",
    "docs/contracts/15-consulta-documental.md",
    "docs/contracts/34-revisao-documental.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/16-comprovantes.md",
    "docs/ux/39-lembretes-documentais.md",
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
    "TASK-0128": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-28"
  ],
  "requisitos": {
    "FR-001": "Recuperar somente evidência autorizada.",
    "FR-002": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Revogar o original antes de recuperar trecho.",
      "esperado": "Sem trecho, citação privada ou memória derivada no retorno."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Repetir o fluxo com a sessão encerrada antes da ação.",
      "esperado": "Sem nova leitura privada, alteração confirmada ou efeito derivado autorizado pela sessão anterior."
    }
  }
}
```

## Objetivo e limites

Delimitar gestão documental inteligente com rag no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Recuperar somente evidência autorizada. Revogar o original antes de recuperar trecho. Sem trecho, citação privada ou memória derivada no retorno.

**Especificações complementares** · [SPEC-313](../database/SPEC-313.md) · [SPEC-314](../database/SPEC-314.md) · [SPEC-214](../contracts/SPEC-214.md) · [SPEC-215](../contracts/SPEC-215.md) · [SPEC-234](../contracts/SPEC-234.md) · [SPEC-237](../contracts/SPEC-237.md) · [SPEC-416](../experience/SPEC-416.md) · [SPEC-439](../experience/SPEC-439.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Contratos.
- Extratos.
- Comprovantes.
- Notas fiscais.
- Documentos pessoais.
- Certidões.
- Escrituras.
- Apólices.
- Documentos tributários.
- Documentos profissionais.
- Garantias.
- Manuais.
- Documentos diversos.
- Armazenamento.
- Importação individual e em lote.
- Organização por categorias, coleções e tags.
- Classificação automática.
- OCR.
- Extração de texto.
- Visualizador integrado.
- Busca textual.
- Busca por metadados.
- RAG.
- Relacionamento entre documentos.
- Privacidade.
- Controle de acesso.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0128** — Conferir backend/src/finance/modules/document e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [FEATURE-28](../../features/FEATURE-28.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [ADR-079](../../adr/ADR-079.md) · [ADR-080](../../adr/ADR-080.md) · [ADR-081](../../adr/ADR-081.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-114](../../adr/ADR-114.md) · [ADR-115](../../adr/ADR-115.md) · [ADR-116](../../adr/ADR-116.md) · [ADR-117](../../adr/ADR-117.md) · [ADR-118](../../adr/ADR-118.md) · [ADR-119](../../adr/ADR-119.md) · [ADR-120](../../adr/ADR-120.md) · [ADR-121](../../adr/ADR-121.md) · [ADR-122](../../adr/ADR-122.md) · [ADR-123](../../adr/ADR-123.md) · [ADR-124](../../adr/ADR-124.md) · [ADR-125](../../adr/ADR-125.md) · [ADR-126](../../adr/ADR-126.md) · [ADR-127](../../adr/ADR-127.md) · [ADR-128](../../adr/ADR-128.md) · [ADR-129](../../adr/ADR-129.md) · [ADR-130](../../adr/ADR-130.md) · [ADR-131](../../adr/ADR-131.md) · [ADR-132](../../adr/ADR-132.md) · [ADR-133](../../adr/ADR-133.md) · [ADR-134](../../adr/ADR-134.md) · [ADR-135](../../adr/ADR-135.md) · [ADR-136](../../adr/ADR-136.md) · [ADR-137](../../adr/ADR-137.md) · [ADR-138](../../adr/ADR-138.md) · [ADR-139](../../adr/ADR-139.md) · [ADR-140](../../adr/ADR-140.md) · [ADR-141](../../adr/ADR-141.md) · [ADR-142](../../adr/ADR-142.md) · [ADR-143](../../adr/ADR-143.md) · [ADR-160](../../adr/ADR-160.md) · [ADR-161](../../adr/ADR-161.md) · [ADR-162](../../adr/ADR-162.md) · [ADR-174](../../adr/ADR-174.md) · [ADR-175](../../adr/ADR-175.md) · [ADR-192](../../adr/ADR-192.md) · [ADR-202](../../adr/ADR-202.md) · [ADR-203](../../adr/ADR-203.md) · [ADR-204](../../adr/ADR-204.md) · [ADR-205](../../adr/ADR-205.md) · [ADR-207](../../adr/ADR-207.md) · [ADR-231](../../adr/ADR-231.md) · [ADR-232](../../adr/ADR-232.md) · [ADR-233](../../adr/ADR-233.md) · [ADR-258](../../adr/ADR-258.md) · [ADR-270](../../adr/ADR-270.md) · [ADR-271](../../adr/ADR-271.md) · [ADR-272](../../adr/ADR-272.md) · [FEATURE-24](../../features/FEATURE-24.md) · [13-metadados](../../data-model/13-metadados.md) · [14-geracoes](../../data-model/14-geracoes.md) · [14-envios](../../contracts/14-envios.md) · [15-consulta-documental](../../contracts/15-consulta-documental.md) · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [37-alertas](../../contracts/37-alertas.md) · [16-comprovantes](../../ux/16-comprovantes.md) · [39-lembretes-documentais](../../ux/39-lembretes-documentais.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
