# SPEC-226 — PB-26 · Classificação em lote com pendências

```yaml
{
  "id": "SPEC-226",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/26-classificacao.md",
    "docs/adr/ADR-023.md",
    "docs/adr/ADR-024.md",
    "docs/adr/ADR-046.md",
    "docs/features/FEATURE-05.md",
    "docs/features/FEATURE-21.md",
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
    "TASK-0226": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-26"
  ],
  "requisitos": {
    "FR-001": "Apresentar os itens aptos e pedir confirmação explícita desse conjunto.",
    "FR-002": "Verificar o limite da decisão PB-26."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Classificação em lote com pendências no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Se 18 de 20 despesas puderem receber a categoria escolhida, oferecer “Classificar 18 despesas” ou voltar à seleção. Manter as outras duas inalteradas. Se uma das 18 mudar antes da gravação, interromper a operação inteira e renovar a revisão. Nunca reduzir o conjunto silenciosamente."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Mudar um dos 18 aptos após revisão de 20.",
      "esperado": "Não gravar subconjunto silencioso."
    }
  }
}
```

## Objetivo e limites

Verificar Classificação em lote com pendências conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Se 18 de 20 despesas puderem receber a categoria escolhida, oferecer “Classificar 18 despesas” ou voltar à seleção. Manter as outras duas inalteradas. Se uma das 18 mudar antes da gravação, interromper a operação inteira e renovar a revisão. Nunca reduzir o conjunto silenciosamente.

Chamadas unárias de Financial para o desktop autenticado. Aplicar os tipos comuns e a validação de propostas da IA. Campos obrigatórios salvo indicação contrária.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0226** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [26-classificacao](../../contracts/26-classificacao.md) · [ADR-023](../../adr/ADR-023.md) · [ADR-024](../../adr/ADR-024.md) · [ADR-046](../../adr/ADR-046.md) · [FEATURE-05](../../features/FEATURE-05.md) · [FEATURE-21](../../features/FEATURE-21.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
