# SPEC-218 — PB-18 · Ferramentas MCP do usuário e da administração

```yaml
{
  "id": "SPEC-218",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/18-ferramentas.md",
    "docs/adr/ADR-046.md",
    "docs/adr/ADR-064.md",
    "docs/adr/ADR-065.md",
    "docs/adr/ADR-067.md",
    "docs/adr/ADR-086.md",
    "docs/adr/ADR-087.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-168.md",
    "docs/adr/ADR-170.md",
    "docs/adr/ADR-231.md",
    "docs/data-model/19-auditoria.md",
    "docs/contracts/04-compatibilidade.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0218": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-18"
  ],
  "requisitos": {
    "FR-001": "Expor uma ferramenta para cada operação autorizada, com entradas, saída e efeito próprios.",
    "FR-002": "Verificar o limite da decisão PB-18."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Ferramentas MCP do usuário e da administração no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Expor uma ferramenta específica para cada finalidade. Manter as duas interfaces no backend modular. Selecionar somente as ferramentas necessárias à etapa atual. Os nomes abaixo são exemplos de contratos. Não criar um serviço por ferramenta. Os adaptadores MCP usam os contratos públicos dos domínios e os tipos da PB-04."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Pedir ferramenta fora do escopo.",
      "esperado": "Servidor recusa a chamada sem efeito."
    }
  }
}
```

## Objetivo e limites

Verificar Ferramentas MCP do usuário e da administração conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Expor uma ferramenta específica para cada finalidade. Manter as duas interfaces no backend modular. Selecionar somente as ferramentas necessárias à etapa atual. Os nomes abaixo são exemplos de contratos. Não criar um serviço por ferramenta. Os adaptadores MCP usam os contratos públicos dos domínios e os tipos da PB-04.

Os campos numerados abaixo pertencem ao contrato interno entre adaptador e orquestrador. Não alteram o protocolo MCP. O servidor deriva interface, identidade, workspace aplicável e rotina da sessão ou identidade de serviço. Recusar parâmetros que tentem substituir esse contexto.

**Amostra de mensagens da referência**

- ToolSelection · 1 · step_id UUID em string, 2 · tools repeated ToolRef · Gerar no servidor por etapa, finalidade, disponibilidade e autorização atual.
- ToolRef · 1 · tool_id string, 2 · version int64 positiva · Identificar o esquema e a versão exatos. Conferir novamente antes da execução.
- ToolInvocation · 1 · step_id string UUID, 2 · tool ToolRef, 3 · intent_key string, 4 · input mensagem tipada da ferramenta · Exigir todos os campos. Recusar combinações incompatíveis, campos extras e ferramentas fora da seleção.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0218** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [18-ferramentas](../../contracts/18-ferramentas.md) · [ADR-046](../../adr/ADR-046.md) · [ADR-064](../../adr/ADR-064.md) · [ADR-065](../../adr/ADR-065.md) · [ADR-067](../../adr/ADR-067.md) · [ADR-086](../../adr/ADR-086.md) · [ADR-087](../../adr/ADR-087.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-168](../../adr/ADR-168.md) · [ADR-170](../../adr/ADR-170.md) · [ADR-231](../../adr/ADR-231.md) · [19-auditoria](../../data-model/19-auditoria.md) · [04-compatibilidade](../../contracts/04-compatibilidade.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
