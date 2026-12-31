# SPEC-007 — Prévia e confirmação da abertura

```yaml
{
  "id": "SPEC-007",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/features/FEATURE-02.md",
    "docs/contracts/17-configuracao.md",
    "docs/contracts/02-conflitos.md",
    "docs/data-model/05-contas.md",
    "docs/data-model/04-lancamentos.md",
    "docs/ux/05-saldo-inicial.md",
    "docs/adr/ADR-381.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md",
    "docs/adr/ADR-088.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "contracts",
    "database",
    "security",
    "desktop",
    "ux"
  ],
  "tarefas": {
    "TASK-0007": "bloqueada"
  },
  "pendencias": [
    "Confirmar o responsável público pela orquestração PB-17 e o vínculo persistente entre resultado e abertura."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Separar prévia e efetivação.",
    "FR-002": "Revalidar a revisão.",
    "FR-003": "Recuperar a intenção.",
    "FR-004": "Distinguir zero de ausência."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Cancelar a revisão de 1.200,00 BRL em 01/12 e confirmar uma nova revisão na mesma conta.",
      "esperado": "Cancelar mantém a conta sem abertura. Confirmação gera saldo 1.200,00 e receita zero."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Em ensaios distintos mudar data, versão ou revogar acesso antes de confirmar.",
      "esperado": "Nenhuma escrita. Exigir nova revisão quando autorizado e ocultar conta revogada."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Interromper a resposta após commit e consultar GetSetupOutcome duas vezes.",
      "esperado": "Uma abertura, um único efeito no saldo."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Comparar adiamento, zero confirmado e abertura negativa em contas independentes.",
      "esperado": "Só as duas últimas têm abertura e preservam o valor com sinal."
    }
  }
}
```

## Objetivo e limites

Aplicar a abertura uma vez, separada do cadastro e das receitas.

## Fluxo e invariantes

SaveSetupDraft usa workspace, etapa, versão, draft e chave nas posições 1 a 5. SetupOpening contém account_id 1, opening_date 2, balance 3 e account_version 4. GetSetupReview retorna a revisão. ConfirmSetupReview recebe workspace_id 1, revision 2, selected 3 e intent_key 4. Financial recalcula e revalida antes de gravar account_openings.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-202](../contracts/SPEC-202.md) · [SPEC-217](../contracts/SPEC-217.md) · [SPEC-304](../database/SPEC-304.md) · [SPEC-305](../database/SPEC-305.md) · [SPEC-405](../experience/SPEC-405.md)

## Impacto e execução

Depende de [SPEC-006](SPEC-006.md).

**TASK-0007** — Usar conta da SPEC-006. Vincular confirmação à revisão e ao efeito financeiro. Consultar GetSetupOutcome com workspace e chave da confirmação após interrupção.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [FEATURE-02](../../features/FEATURE-02.md) · [17-configuracao](../../contracts/17-configuracao.md) · [02-conflitos](../../contracts/02-conflitos.md) · [05-contas](../../data-model/05-contas.md) · [04-lancamentos](../../data-model/04-lancamentos.md) · [05-saldo-inicial](../../ux/05-saldo-inicial.md) · [ADR-381](../../adr/ADR-381.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md) · [ADR-088](../../adr/ADR-088.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
