# SPEC-033 — Revisão transversal das fronteiras

```yaml
{
  "id": "SPEC-033",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/architecture/REVIEW.md",
    "docs/adr/ADR-386.md",
    "docs/roadmap/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "operations"
  ],
  "tarefas": {
    "TASK-0033": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "REV-01",
    "REV-02",
    "REV-03",
    "REV-04",
    "REV-05",
    "REV-06",
    "REV-07",
    "REV-08",
    "REV-09",
    "REV-10",
    "REV-11",
    "REV-12"
  ],
  "requisitos": {
    "FR-001": "Consolidar filas no worker inicial.",
    "FR-002": "Aplicar complexidade proporcional.",
    "FR-003": "Respeitar a propriedade de cada domínio.",
    "FR-004": "Revalidar acesso individual.",
    "FR-005": "Preservar uso manual sem LLM.",
    "FR-006": "Governar consumo compartilhado.",
    "FR-007": "Versionar configurações críticas.",
    "FR-008": "Estender idempotência a comandos e efeitos.",
    "FR-009": "Medir BGE-M3 antes de dimensionar.",
    "FR-010": "Separar cadastros globais e privados.",
    "FR-011": "Entregar versões intermediárias utilizáveis.",
    "FR-012": "Preservar histórico e rastreabilidade modular."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Concorrer importação e consulta interativa.",
      "esperado": "Servidor, scheduler e embeddings permanecem separados e a fila pesada respeita capacidade."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Comparar cadastro simples e liquidação.",
      "esperado": "O transporte não contém regra e a liquidação preserva as invariantes do domínio."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Consultar projeção de saldo no planejamento.",
      "esperado": "Planning consome contrato de Financial sem gravar no livro."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Revogar a permissão depois da prévia.",
      "esperado": "Não há confirmação ou leitura privada."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Desabilitar o provedor e registrar despesa.",
      "esperado": "O caminho determinístico funciona sem chamada externa."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Saturar fila de embeddings.",
      "esperado": "Limites são observáveis, com capacidade reservada às prioridades."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Alterar configuração durante uma tarefa.",
      "esperado": "Identifica-se a revisão usada antes e depois da alteração."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Repetir envio após perda de resposta.",
      "esperado": "Não se duplicam gravação, notificação ou efeito do consumidor."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Rodar corpus sintético com carga registrada.",
      "esperado": "Comparativo de qualidade, latência, memória e custo sem inferir capacidade não medida."
    },
    "CT-010": {
      "rev": 1,
      "cobre": [
        "FR-010"
      ],
      "acao": "Criar instituição privada em A e consultar B.",
      "esperado": "Ela não aparece em B nem no catálogo global."
    },
    "CT-011": {
      "rev": 1,
      "cobre": [
        "FR-011"
      ],
      "acao": "Comparar primeiro incremento com a opção B vigente.",
      "esperado": "O cenário manual é executável antes das funções de IA."
    },
    "CT-012": {
      "rev": 1,
      "cobre": [
        "FR-012"
      ],
      "acao": "Atualizar regra e revisar cenário afetado.",
      "esperado": "O ID original continua rastreável e o CT anterior não comprova a nova revisão."
    }
  }
}
```

## Objetivo e limites

Aplicar as doze revisões em conjunto com as arquiteturas.

## Fluxo e invariantes

Cada CT corresponde à REV de mesmo número. A sequência vigente é a opção B do roadmap.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0033** — Revisar os consumidores e registrar evidências por REV. Não provisionar infraestrutura externa.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **operations** — Usar apenas ambiente local, sem publicar. Registrar saída, falhas e recuperação sem segredos ou conteúdo privado. Encerrar os processos criados pelo ensaio.

Fontes · [REVIEW](../../architecture/REVIEW.md) · [ADR-386](../../adr/ADR-386.md) · [REVIEW](../../roadmap/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
