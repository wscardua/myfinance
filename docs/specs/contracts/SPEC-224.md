# SPEC-224 — PB-24 · Prévia de mesclagem de categorias e fornecedores

```yaml
{
  "id": "SPEC-224",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/24-mesclagem.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-06.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/23-cadastros.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0224": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-24"
  ],
  "requisitos": {
    "FR-001": "O servidor calcula o impacto autorizado e identifica impedimentos antes de habilitar a confirmação.",
    "FR-002": "Verificar o limite da decisão PB-24."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Prévia de mesclagem de categorias e fornecedores no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Mostrar qual cadastro permanecerá ativo, quantos vínculos serão consolidados e quais escolhas exigem revisão. Por exemplo, se dois fornecedores tiverem categorias padrão diferentes, explicitar que prevalecerá a do destino para usos futuros. Permitir desistir sem alterar os cadastros."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Alterar o destino após prévia.",
      "esperado": "Mesclagem antiga é recusada."
    }
  }
}
```

## Objetivo e limites

Verificar Prévia de mesclagem de categorias e fornecedores conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Mostrar qual cadastro permanecerá ativo, quantos vínculos serão consolidados e quais escolhas exigem revisão. Por exemplo, se dois fornecedores tiverem categorias padrão diferentes, explicitar que prevalecerá a do destino para usos futuros. Permitir desistir sem alterar os cadastros.

Chamadas unárias de Financial para usuário autenticado no desktop. Usar os tipos comuns. Campos obrigatórios salvo indicação contrária.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0224** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [24-mesclagem](../../contracts/24-mesclagem.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-06](../../features/FEATURE-06.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [06-operacoes](../../contracts/06-operacoes.md) · [23-cadastros](../../contracts/23-cadastros.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
