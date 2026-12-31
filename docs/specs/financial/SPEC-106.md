# SPEC-106 — FEATURE-06 · FORNECEDORES

```yaml
{
  "id": "SPEC-106",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.2",
  "fontes": [
    "docs/features/FEATURE-06.md",
    "docs/contracts/COVERAGE.md",
    "docs/features/REVIEW.md",
    "docs/features/FEATURE-21.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/24-mesclagem.md",
    "docs/ux/38-cadastros.md",
    "docs/features/PENDING.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "financial",
    "database",
    "security"
  ],
  "tarefas": {
    "TASK-0106": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "FEATURE-06",
    "Q06"
  ],
  "requisitos": {
    "FR-001": "Permitir fornecedor por texto ou vínculo.",
    "FR-002": "Q06 · Permitir registrar uma despesa sem fornecedor, com nome livre ou com vínculo a um cadastro. Sugerir correspondências por nome, abreviações e apelidos entre fornecedores autorizados do workspace. Oferecer criação ou vínculo posterior mediante confirmação, preservando a descrição original. Manter os cadastros privados por workspace. O texto livre não cria cadastro automaticamente, conforme a REV-10.",
    "FR-003": "Respeitar os limites de leitura e execução da funcionalidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Informar apenas nome livre.",
      "esperado": "Nenhum cadastro é criado implicitamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Conferir o caso da questão 6 do refinamento funcional.",
      "esperado": "Salvar “MERCEARIA CENTRAL LTDA” como nome livre. Vincular depois a “Mercearia Central” e conferir que a descrição original e o valor continuam disponíveis."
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

Delimitar fornecedores no catálogo. A entrega cobre o recorte do backlog vinculado.

## Fluxo e invariantes

Permitir fornecedor por texto ou vínculo. Informar apenas nome livre. Nenhum cadastro é criado implicitamente.

**Especificações complementares** · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-224](../contracts/SPEC-224.md) · [SPEC-438](../experience/SPEC-438.md)

### Pontos do catálogo para revisão

Conferir na fonte o alcance de cada item antes de detalhar novas operações.

- Pessoas físicas e jurídicas.
- Nomes alternativos e aliases.
- Identificação em extratos.
- Categoria padrão.
- Histórico financeiro.
- Documentos relacionados.
- Identificação de duplicidades.
- Mesclagem de fornecedores.
- Reconhecimento inteligente.
- Sugestão de criação quando inexistente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0106** — Conferir backend/src/finance/modules/financial e as superfícies autorizadas. Usar a matriz de cobertura para selecionar as PB, MD e UX do caso. Isolar operações com especificação incompleta antes de programar.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [FEATURE-06](../../features/FEATURE-06.md) · [COVERAGE](../../contracts/COVERAGE.md) · [REVIEW](../../features/REVIEW.md) · [FEATURE-21](../../features/FEATURE-21.md) · [23-cadastros](../../contracts/23-cadastros.md) · [24-mesclagem](../../contracts/24-mesclagem.md) · [38-cadastros](../../ux/38-cadastros.md) · [PENDING](../../features/PENDING.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
