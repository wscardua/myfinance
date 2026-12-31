# SPEC-008 — Despesa paga e recuperação da intenção

```yaml
{
  "id": "SPEC-008",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "V0.1",
  "fontes": [
    "docs/features/FEATURE-03.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/data-model/04-lancamentos.md",
    "docs/data-model/05-contas.md",
    "docs/data-model/06-precisao.md",
    "docs/ux/01-area-de-trabalho.md",
    "docs/ux/38-cadastros.md",
    "docs/architecture/ARQ-05-financial.md",
    "docs/development/INDEX.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/V01.md",
    "docs/contracts/COVERAGE.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-001",
    "REL-003",
    "REL-004"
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
    "TASK-0008": "bloqueada"
  },
  "pendencias": [
    "Conferir limites de texto, numeração e detalhes dos erros por campo na PB-06 antes de gerar o cliente."
  ],
  "decisoes": [],
  "requisitos": {
    "FR-001": "Efetivar uma única despesa.",
    "FR-002": "Preservar centavos.",
    "FR-003": "Rejeitar entradas inválidas.",
    "FR-004": "Impedir envio duplicado.",
    "FR-005": "Proteger o recibo.",
    "FR-006": "Preservar atomicidade."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Debitar 50,00 BRL em 02/12 sem categoria sobre 1.200,00 BRL. Perder a resposta, consultar e repetir a intenção.",
      "esperado": "Uma despesa A classificar, mesmo operation_id e version, saldo 1.150,00 e resultado −50,00."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Debitar 0,01 BRL sobre a abertura isolada.",
      "esperado": "Saldo 1.199,99 BRL, soma das partidas por moeda igual a zero."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Testar USD, valor zero, dois fornecedores e texto em branco separadamente.",
      "esperado": "INVALID_ARGUMENT nas entradas inválidas, sem alteração do livro ou do saldo."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Simular queda após envio, reabrir e receber UNKNOWN.",
      "esperado": "Mostrar Salvamento não confirmado e Verificar salvamento. Preservar a chave sem novo envio automático."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Após confirmar, retirar acesso e consultar o resultado.",
      "esperado": "Nenhum recibo ou identificador privado retorna."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Interromper antes do commit entre escrita do livro e atualização do saldo.",
      "esperado": "Nenhum efeito financeiro ou evento confirmado. A mesma intenção pode ser reconciliada."
    }
  }
}
```

## Objetivo e limites

Registrar uma despesa manual no desktop com uma conta autorizada. Sem parcelamento ou câmbio.

## Fluxo e invariantes

RecordExpense recebe context 1, account_id 2, amount 3, effective_date 4, category_id 5 opcional e description 6 opcional. Aceitar no máximo um entre supplier_id 7 e supplier_name 8. O servidor deriva o autor e valida conta, moeda e vínculos. Persistir operação, partidas balanceadas, saldo, intenção e evento na mesma transação.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

**Contratos, dados e experiência** · [SPEC-201](../contracts/SPEC-201.md) · [SPEC-204](../contracts/SPEC-204.md) · [SPEC-206](../contracts/SPEC-206.md) · [SPEC-304](../database/SPEC-304.md) · [SPEC-305](../database/SPEC-305.md) · [SPEC-306](../database/SPEC-306.md) · [SPEC-401](../experience/SPEC-401.md) · [SPEC-438](../experience/SPEC-438.md)

## Impacto e execução

Depende de [SPEC-007](SPEC-007.md).

**TASK-0008** — Após SPEC-007, integrar Financial, transporte e painel do desktop. GetWriteOutcome recebe workspace de origem 1, operação 2 e chave 3. SUCCEEDED identifica o recurso autorizado, FAILED informa motivo seguro e UNKNOWN mantém a intenção. Repetição autorizada idêntica devolve o recibo original.

- **financial** — Financial usa decimal exato e moeda explícita. Compare o saldo com as partidas por moeda e data de efeito. Reenvio da intenção não duplica efeitos. Preserve liquidações e separe projeções.
- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **desktop** — Renderer sem credencial. Expor a ação tipada pelo preload, conferir origem e argumentos no main e descartar respostas de sessão anterior.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [FEATURE-03](../../features/FEATURE-03.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [06-operacoes](../../contracts/06-operacoes.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [04-lancamentos](../../data-model/04-lancamentos.md) · [05-contas](../../data-model/05-contas.md) · [06-precisao](../../data-model/06-precisao.md) · [01-area-de-trabalho](../../ux/01-area-de-trabalho.md) · [38-cadastros](../../ux/38-cadastros.md) · [ARQ-05-financial](../../architecture/ARQ-05-financial.md) · [INDEX](../../development/INDEX.md) · [REVIEW](../../architecture/REVIEW.md) · [V01](../../roadmap/V01.md) · [COVERAGE](../../contracts/COVERAGE.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
