# SPEC-234 — PB-34 · Revisão conjunta de campos documentais

```yaml
{
  "id": "SPEC-234",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/34-revisao-documental.md",
    "docs/adr/ADR-123.md",
    "docs/adr/ADR-124.md",
    "docs/data-model/13-metadados.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/03-paginacao.md",
    "docs/contracts/15-consulta-documental.md",
    "docs/contracts/37-alertas.md",
    "docs/ux/16-comprovantes.md",
    "docs/ux/39-lembretes-documentais.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0234": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-34"
  ],
  "requisitos": {
    "FR-001": "Salvar em uma transação as decisões individuais selecionadas pelo usuário.",
    "FR-002": "Verificar o limite da decisão PB-34."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Revisão conjunta de campos documentais no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Em um comprovante, permitir corrigir o valor, confirmar a data e deixar o fornecedor pendente. Mostrar “Salvar 2 campos revisados”. Permitir salvar um só campo. Exigir uma escolha explícita para cada campo incluído, sem aprovação geral das leituras automáticas."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Alterar documento antes de salvar revisão.",
      "esperado": "Impedir aplicação sobre versão trocada."
    }
  }
}
```

## Objetivo e limites

Verificar Revisão conjunta de campos documentais conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Em um comprovante, permitir corrigir o valor, confirmar a data e deixar o fornecedor pendente. Mostrar “Salvar 2 campos revisados”. Permitir salvar um só campo. Exigir uma escolha explícita para cada campo incluído, sem aprovação geral das leituras automáticas.

Chamadas unárias de Documents para o desktop autenticado. Aplicar os tipos comuns e o perfil por tipo documental. Campos obrigatórios salvo indicação contrária.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0234** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [34-revisao-documental](../../contracts/34-revisao-documental.md) · [ADR-123](../../adr/ADR-123.md) · [ADR-124](../../adr/ADR-124.md) · [13-metadados](../../data-model/13-metadados.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [03-paginacao](../../contracts/03-paginacao.md) · [15-consulta-documental](../../contracts/15-consulta-documental.md) · [37-alertas](../../contracts/37-alertas.md) · [16-comprovantes](../../ux/16-comprovantes.md) · [39-lembretes-documentais](../../ux/39-lembretes-documentais.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
