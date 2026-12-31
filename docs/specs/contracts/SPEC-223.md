# SPEC-223 — PB-23 · Edição de cadastros por campo

```yaml
{
  "id": "SPEC-223",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/23-cadastros.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-043.md",
    "docs/adr/ADR-050.md",
    "docs/adr/ADR-176.md",
    "docs/features/FEATURE-02.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-06.md",
    "docs/features/FEATURE-14.md",
    "docs/features/FEATURE-15.md",
    "docs/features/FEATURE-32.md",
    "docs/data-model/01-chaves.md",
    "docs/data-model/02-acesso.md",
    "docs/data-model/05-contas.md",
    "docs/data-model/07-criptoativos.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/10-carteira.md",
    "docs/contracts/17-configuracao.md",
    "docs/contracts/38-abertura-cripto.md",
    "docs/ux/23-acesso.md",
    "docs/ux/37-cadastro-cripto.md",
    "docs/ux/38-cadastros.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [
    "REL-002",
    "REL-005",
    "REL-008",
    "REL-009"
  ],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0223": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-23"
  ],
  "requisitos": {
    "FR-001": "Enviar os valores editados e uma lista explícita dos campos que devem mudar.",
    "FR-002": "Verificar o limite da decisão PB-23."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Edição de cadastros por campo no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Aplicar uma convenção comum aos métodos de edição de cada domínio. Manter contratos próprios para criação, mudança de titularidade, permissões, arquivamento, mesclagem e operações financeiras. Uma edição de nome nunca altera o saldo, o histórico, a moeda ou a visibilidade."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Editar só o nome.",
      "esperado": "Campos fora da máscara permanecem intactos."
    }
  }
}
```

## Objetivo e limites

Verificar Edição de cadastros por campo conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Aplicar uma convenção comum aos métodos de edição de cada domínio. Manter contratos próprios para criação, mudança de titularidade, permissões, arquivamento, mesclagem e operações financeiras. Uma edição de nome nunca altera o saldo, o histórico, a moeda ou a visibilidade.

Cada método unário recebe uma mensagem específica com os mesmos quatro campos externos. Usar os tipos comuns. A sessão determina a identidade. O servidor verifica o vínculo, o recurso e cada campo solicitado antes de gravar.

**Amostra de mensagens da referência**

- UpdateAccount · 2 · name string · Conta autorizada. Preservar instituição, moeda e saldo.
- UpdateCategory · 2 · name, 3 · icon e 4 · color strings · Categoria do workspace. Preservar direção e hierarquia.
- UpdateSupplier · 2 · name e 3 · default_category_id strings · Fornecedor privado. Validar a referência UUID à categoria. Permitir removê-la sem reclassificar compras passadas.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0223** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [23-cadastros](../../contracts/23-cadastros.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-043](../../adr/ADR-043.md) · [ADR-050](../../adr/ADR-050.md) · [ADR-176](../../adr/ADR-176.md) · [FEATURE-02](../../features/FEATURE-02.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-06](../../features/FEATURE-06.md) · [FEATURE-14](../../features/FEATURE-14.md) · [FEATURE-15](../../features/FEATURE-15.md) · [FEATURE-32](../../features/FEATURE-32.md) · [01-chaves](../../data-model/01-chaves.md) · [02-acesso](../../data-model/02-acesso.md) · [05-contas](../../data-model/05-contas.md) · [07-criptoativos](../../data-model/07-criptoativos.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [03-paginacao](../../contracts/03-paginacao.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [06-operacoes](../../contracts/06-operacoes.md) · [10-carteira](../../contracts/10-carteira.md) · [17-configuracao](../../contracts/17-configuracao.md) · [38-abertura-cripto](../../contracts/38-abertura-cripto.md) · [23-acesso](../../ux/23-acesso.md) · [37-cadastro-cripto](../../ux/37-cadastro-cripto.md) · [38-cadastros](../../ux/38-cadastros.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
