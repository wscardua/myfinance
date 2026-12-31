# SPEC-204 — PB-04 · Compatibilidade dos clientes e tipos comuns

```yaml
{
  "id": "SPEC-204",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/04-compatibilidade.md",
    "docs/adr/ADR-051.md",
    "docs/adr/ADR-298.md",
    "docs/adr/ADR-302.md",
    "docs/architecture/ARQ-03-grpc.md",
    "docs/data-model/06-precisao.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/02-conflitos.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0204": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-04"
  ],
  "requisitos": {
    "FR-001": "O servidor informa quais operações opcionais estão disponíveis para a versão e o contexto atuais.",
    "FR-002": "Verificar o limite da decisão PB-04."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Compatibilidade dos clientes e tipos comuns no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Combinar a versão do cliente com as capacidades disponíveis no contexto atual. Usar uma consulta unária GetClientCapabilities no serviço existente de cada superfície, com mensagens comuns em finance.common.v1. Restringir a resposta às funções conhecidas e aplicáveis ao cliente autenticado. Separar portal administrativo e desktop. A lista orienta a interface. O servidor verifica versão, autorização, escopo, recurso e disponibilidade a cada operação, inclusive após revogação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Omitir capacidade opcional.",
      "esperado": "Cliente não habilita a operação ausente."
    }
  }
}
```

## Objetivo e limites

Verificar Compatibilidade dos clientes e tipos comuns conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Combinar a versão do cliente com as capacidades disponíveis no contexto atual. Usar uma consulta unária GetClientCapabilities no serviço existente de cada superfície, com mensagens comuns em finance.common.v1. Restringir a resposta às funções conhecidas e aplicáveis ao cliente autenticado. Separar portal administrativo e desktop. A lista orienta a interface. O servidor verifica versão, autorização, escopo, recurso e disponibilidade a cada operação, inclusive após revogação.

Usar a versão do cliente e a sessão dos metadados. Consultar após autenticação, troca de espaço e reconexão. Descartar resultados atrasados de outro contexto. Se a consulta falhar, manter somente o conjunto básico já compatível e autorizado. Ignorar capacidades desconhecidas. Clientes anteriores continuam sujeitos à versão mínima. Uma falha de autenticação ou revogação impede o uso de permissões em cache.

**Amostra de mensagens da referência**

- GetClientCapabilitiesRequest · 1 · workspace_id · string UUID opcional. Exigir para funções do espaço. Sem o campo, consultar apenas o contexto global permitido.
- GetClientCapabilitiesResponse · 1 · capabilities · repeated string de identificadores estáveis e distintos. Ausência de um identificador desabilita a função opcional correspondente.
- GetClientCapabilitiesResponse · 2 · revision · string opaca obrigatória que identifica a configuração consultada. Não serve como credencial.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0204** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [ADR-051](../../adr/ADR-051.md) · [ADR-298](../../adr/ADR-298.md) · [ADR-302](../../adr/ADR-302.md) · [ARQ-03-grpc](../../architecture/ARQ-03-grpc.md) · [06-precisao](../../data-model/06-precisao.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [02-conflitos](../../contracts/02-conflitos.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
