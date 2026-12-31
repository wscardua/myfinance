# SPEC-069 — L09 · Exportação e portabilidade dos dados dos usuários

```yaml
{
  "id": "SPEC-069",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/GAPS.md",
    "docs/adr/ADR-192.md",
    "docs/adr/ADR-202.md",
    "docs/adr/ADR-203.md",
    "docs/adr/ADR-204.md",
    "docs/adr/ADR-205.md",
    "docs/adr/ADR-206.md",
    "docs/adr/ADR-207.md",
    "docs/adr/ADR-208.md",
    "docs/adr/ADR-209.md",
    "docs/adr/ADR-210.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "async"
  ],
  "tarefas": {
    "TASK-0069": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "L09"
  ],
  "requisitos": {
    "FR-001": "Exportação e portabilidade dos dados dos usuários"
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Revogar acesso durante geração de exportação.",
      "esperado": "Arquivo não libera conteúdo protegido e o acesso é revisto."
    }
  }
}
```

## Objetivo e limites

Produzir evidência para L09. A lacuna permanece aberta até conferência do resultado.

## Fluxo e invariantes

Comparar resumo e pacote da exportação integral ou seletiva, verificando isolamento por workspace, autorização por recurso, filtros e seleção explícita de documentos e anexos. Testar a concessão e revogação da exportação de recursos de terceiros sem alterar a consulta. Verificar permissões distintas por titularidade em pacotes mistos. Conferir o bloqueio do pacote anterior e a nova confirmação após revogação durante a geração ou antes do download. Comparar CSV e JSON quanto a registros, vínculos autorizados, precisão decimal, taxas históricas e separação entre previsto e realizado. Conferir índices, caminhos, contagens e referências aos anexos no ZIP. Validar avisos privados e download exclusivo pelo solicitante, inclusive após revogação. Verificar expiração em 24 horas, exclusão antecipada e nova tentativa de limpeza sem afetar os originais. Testar a tolerância de 15 minutos, o bloqueio de reconexões e a interrupção por revogação. MFA na exportação integral adiado para melhoria futura, fora do critério da V1.0

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0069** — Conferir o relatório no ponto do backlog indicado para L09. Registrar limites da medição e divergências. Não publicar nem provisionar capacidade.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [GAPS](../../architecture/GAPS.md) · [ADR-192](../../adr/ADR-192.md) · [ADR-202](../../adr/ADR-202.md) · [ADR-203](../../adr/ADR-203.md) · [ADR-204](../../adr/ADR-204.md) · [ADR-205](../../adr/ADR-205.md) · [ADR-206](../../adr/ADR-206.md) · [ADR-207](../../adr/ADR-207.md) · [ADR-208](../../adr/ADR-208.md) · [ADR-209](../../adr/ADR-209.md) · [ADR-210](../../adr/ADR-210.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
