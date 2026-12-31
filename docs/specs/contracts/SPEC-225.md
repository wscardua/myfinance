# SPEC-225 — PB-25 · Arquivamento com pendências

```yaml
{
  "id": "SPEC-225",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/25-arquivamento.md",
    "docs/adr/ADR-043.md",
    "docs/adr/ADR-050.md",
    "docs/features/FEATURE-02.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-09.md",
    "docs/data-model/10-faturas.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0225": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-25"
  ],
  "requisitos": {
    "FR-001": "Bloquear quando houver saldo, posição ou dependência que precise do cadastro ativo. Permitir obrigações que possam seguir integralmente por outro registro já vinculado.",
    "FR-002": "Verificar o limite da decisão PB-25."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Arquivamento com pendências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Retirar o cadastro de novas operações e manter o histórico autorizado. Não transferir saldos, alterar categorias, cancelar recorrências ou quitar dívidas automaticamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Arquivar conta com saldo impeditivo.",
      "esperado": "Conta permanece ativa."
    }
  }
}
```

## Objetivo e limites

Verificar Arquivamento com pendências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Retirar o cadastro de novas operações e manter o histórico autorizado. Não transferir saldos, alterar categorias, cancelar recorrências ou quitar dívidas automaticamente.

Chamadas unárias de Financial para o desktop autenticado. Aplicar os tipos comuns.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0225** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [25-arquivamento](../../contracts/25-arquivamento.md) · [ADR-043](../../adr/ADR-043.md) · [ADR-050](../../adr/ADR-050.md) · [FEATURE-02](../../features/FEATURE-02.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-09](../../features/FEATURE-09.md) · [10-faturas](../../data-model/10-faturas.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
