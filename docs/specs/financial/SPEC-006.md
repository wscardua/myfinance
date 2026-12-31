# SPEC-006 — Conta privada em BRL

```yaml
{
  "id": "SPEC-006",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/features/FEATURE-02.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/03-paginacao.md",
    "docs/data-model/05-contas.md",
    "docs/ux/38-cadastros.md",
    "docs/adr/ADR-175.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-008",
    "REL-002",
    "REL-009",
    "REL-010"
  ],
  "extensoes": [
    "financial",
    "contracts",
    "database",
    "security",
    "desktop",
    "ux"
  ],
  "tarefas": {
    "TASK-0006": "bloqueada"
  },
  "pendencias": [
    "Fechar enumerações, restrições de nome e erros de origem da instituição na PB-23."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Deduplicar a criação.",
    "FR-002": "Impedir troca de conteúdo.",
    "FR-003": "Recuperar após interrupção.",
    "FR-004": "Revalidar a instituição."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Enviar concorrentemente duas vezes a chave C com nome Casa, conta corrente e mesma instituição BRL.",
      "esperado": "Uma conta privada e um recibo, saldo zero e has_opening falso."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Reutilizar C já confirmada com outro nome.",
      "esperado": "Recusa sem criar conta nem mudar o recibo."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Descartar a resposta e consultar a intenção cadastral original.",
      "esperado": "Retorna o ID autorizado. UNKNOWN mantém a pendência sem outra criação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Informar origem errada ou instituição privada de B em A.",
      "esperado": "Nenhum efeito parcial, nem conversão para nome livre."
    }
  }
}
```

## Objetivo e limites

Cadastrar uma conta sem efetivar saldo de abertura.

## Fluxo e invariantes

SearchFormCatalog distingue instituição global de privada. CreateAccount recebe context 1, name 2, kind 3, currency_code 4, institution_id 5 e institution_origin 6. Validar a escolha novamente. Criar conta, acesso, conta contábil, saldo zero, recibo e auditoria atomicamente.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-201](../contracts/SPEC-201.md) · [SPEC-203](../contracts/SPEC-203.md) · [SPEC-223](../contracts/SPEC-223.md) · [SPEC-305](../database/SPEC-305.md) · [SPEC-438](../experience/SPEC-438.md)

## Impacto e execução

Depende de [SPEC-005](../identity/SPEC-005.md).

**TASK-0006** — Após SPEC-005, implementar no módulo Financial e no formulário de contas. ListAccounts filtra antes de paginar. Usar GetWriteOutcome no serviço de contas.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [FEATURE-02](../../features/FEATURE-02.md) · [23-cadastros](../../contracts/23-cadastros.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [03-paginacao](../../contracts/03-paginacao.md) · [05-contas](../../data-model/05-contas.md) · [38-cadastros](../../ux/38-cadastros.md) · [ADR-175](../../adr/ADR-175.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
