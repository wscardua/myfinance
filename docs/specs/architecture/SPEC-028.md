# SPEC-028 — ARQ-08 · Arquitetura documental e RAG

```yaml
{
  "id": "SPEC-028",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-08-documents.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-08-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security",
    "async"
  ],
  "tarefas": {
    "TASK-0028": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-08"
  ],
  "requisitos": {
    "FR-001": "Processar por perfil e versão com evidência rastreável."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Reprocessar um documento corrigido e retirar acesso ao original.",
      "esperado": "Gerações não se misturam e a recuperação não expõe o conteúdo revogado."
    }
  }
}
```

## Objetivo e limites

Processar por perfil e versão com evidência rastreável. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-614 · Perfis, classificação e piloto documental
- SPEC-621 · Extração, correções e evidências
- SPEC-629 · Reenvio, busca e contexto
- SPEC-636 · Avaliação e ativação da recuperação documental

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0028** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-08-review](../../architecture/ARQ-08-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
