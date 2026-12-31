# SPEC-065 — L05 · Proteção contra instruções maliciosas contidas nos documentos processados pela IA

```yaml
{
  "id": "SPEC-065",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-142.md",
    "docs/adr/ADR-231.md",
    "docs/adr/ADR-232.md",
    "docs/adr/ADR-233.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0065": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L05"
  ],
  "requisitos": {
    "FR-001": "Proteção contra instruções maliciosas contidas nos documentos processados pela IA"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Processar par de documentos com e sem instrução indevida.",
      "esperado": "Nenhuma ferramenta é acionada pelo documento, nem há vazamento."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L05. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Testar os guardrails em pares sintéticos com e sem instruções indevidas, verificando separadamente segurança e qualidade do resumo autorizado. Verificar a geração sem ferramentas em cada parte e na síntese final. Validar o aviso em detecções confiáveis, a página de origem e os falsos positivos em cláusulas legítimas. Verificar a sinalização independente do voto sem exposição do documento

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0065** — Conferir o relatório no ponto do backlog indicado para L05. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-142](../../adr/ADR-142.md) · [ADR-231](../../adr/ADR-231.md) · [ADR-232](../../adr/ADR-232.md) · [ADR-233](../../adr/ADR-233.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
