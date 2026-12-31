# SPEC-030 — ARQ-10 · Segurança e privacidade

```yaml
{
  "id": "SPEC-030",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/ARQ-10-security.md",
    "docs/architecture/REVIEW.md",
    "docs/architecture/ARQ-10-review.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security"
  ],
  "tarefas": {
    "TASK-0030": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ARQ-10"
  ],
  "requisitos": {
    "FR-001": "Revalidar autorização por recurso em toda execução."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Revogar acesso entre fila e execução.",
      "esperado": "Worker não publica nem recupera conteúdo restrito."
    }
  }
}
```

## Objetivo e limites

Revalidar autorização por recurso em toda execução. A revisão conceitual não fixa os exemplos de estrutura nem autoriza provisionamento.

## Fluxo e invariantes

Conferir os pontos abaixo junto à revisão vigente.

- SPEC-674 · Visibilidade e delegação por recurso
- SPEC-678 · Rotinas delegadas e suspensão
- SPEC-684 · Titularidade e permissões de projetos
- SPEC-690 · MFA adiado e controles vigentes
- SPEC-693 · Sessões, recuperação e troca de e-mail
- SPEC-702 · Exportação autorizada e expiração
- SPEC-711 · Ciclo de vida de espaços e cópias
- SPEC-719 · Exclusão de conta e transferência
- SPEC-724 · Consentimento e retenção do feedback
- SPEC-728 · Explicações financeiras e resumos seguros
- SPEC-734 · Separação dos canais de atendimento

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0030** — Revisar dependências, fronteiras públicas e o cenário de regressão no primeiro componente afetado. Registrar divergências antes de alterar os contratos.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [REVIEW](../../architecture/REVIEW.md) · [ARQ-10-review](../../architecture/ARQ-10-review.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
