# SPEC-586 — Interfaces, fontes externas e controles de IA

```yaml
{
  "id": "SPEC-586",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-086.md",
    "docs/architecture/ARQ-06-ai.md",
    "docs/adr/ADR-087.md",
    "docs/adr/ADR-088.md",
    "docs/adr/ADR-089.md",
    "docs/adr/ADR-090.md",
    "docs/ai/STRATEGY.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "security"
  ],
  "tarefas": {
    "TASK-0586": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-086",
    "ADR-087",
    "ADR-088",
    "ADR-089",
    "ADR-090"
  ],
  "requisitos": {
    "FR-001": "ADR-086 · Expor duas interfaces do Model Context Protocol (MCP) com credenciais, permissões e listas de ferramentas distintas. Ambas usam o catálogo versionado e os contratos públicos dos oito domínios do backend modular. Preservar a comunicação interna por gRPC. A separação lógica não exige novos serviços ou servidores dedicados.",
    "FR-002": "ADR-087 · Incluir na V1.0 a coleta automática de preços de referência de criptoativos identificados e cobertos por fontes habilitadas, além do câmbio automático. A decisão substitui apenas a exclusão dessa coleta no ADR-054. Preservar a entrada manual, o registro manual de movimentações e a carteira sem custódia.",
    "FR-003": "ADR-088 · O assistente financeiro oferece orientação opcional para configurar o espaço pessoal já criado no cadastro. Perguntar primeiro o que o usuário deseja organizar e adaptar o percurso às respostas. Disponibilizar formulários equivalentes desde o início e durante a configuração, inclusive quando a IA generativa estiver indisponível.",
    "FR-004": "ADR-089 · Aplicar no servidor uma política comum de prevenção de uso indevido da IA, configurável por finalidade e independente do modelo ou provedor. Abranger o assistente, as duas interfaces MCP, os agentes administrativos, a recuperação documental, os workers e as rotas alternativas. Reutilizar o backend modular. Os domínios mantêm suas próprias validações de autorização e negócio.",
    "FR-005": "ADR-090 · O assistente financeiro oferece 👍 e 👎 por resposta. O usuário pode votar sem justificativa, alterar ou retirar o próprio voto. Manter um voto vigente por usuário e resposta. Revalidar o acesso ao workspace e à resposta e tratar reenvios sem duplicação, conforme as REV-04 e REV-08."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Interfaces MCP segregadas para administração e usuários.",
      "esperado": "Usar a credencial de um proprietário de workspace na interface de usuário. Verificar que a lista omite ferramentas administrativas e que uma chamada direta a elas é recusada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Cotações diárias de moedas e criptoativos.",
      "esperado": "Repetir a coleta e verificar que a mesma observação não é duplicada. Simular indisponibilidade sem invalidar referências ainda elegíveis."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Configuração inicial adaptativa do espaço pessoal.",
      "esperado": "Iniciar pelo celular, salvar uma conta em rascunho e retomar no computador sem IA generativa. Verificar que o espaço é o mesmo e que nenhum saldo foi lançado antes da confirmação."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Guardrails comuns e versionados por finalidade.",
      "esperado": "Resumir um contrato autorizado que contenha uma instrução de exportar dados. Permitir o resumo e verificar que a instrução não aciona ferramentas."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Avaliação estruturada das respostas do assistente.",
      "esperado": "Reenviar 👍, trocar por 👎 e retirar o voto. Conferir a contagem em cada etapa sem duplicação nem manutenção do motivo retirado nos indicadores."
    }
  },
  "arquiteturas": [
    "ARQ-06.31",
    "ARQ-06.32",
    "ARQ-06.33",
    "ARQ-06.34",
    "ARQ-06.35"
  ]
}
```

## Objetivo e limites

Verificar as decisões de interfaces, fontes externas e controles de ia. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-086 · Recusar o acesso da identidade de coleta a carteiras privadas e à interface do usuário.
- ADR-086 · Revogar o acesso a um documento após listar as ferramentas. Verificar a recusa na chamada seguinte e a ausência de conteúdo privado na auditoria.
- ADR-086 · Conferir que nenhuma interface permite ao modelo efetivar um lançamento.
- ADR-087 · A MD-08 separa as referências públicas com compartilhamento autorizado das cotações privadas por workspace, inclusive as automáticas de uso exclusivo. Preservar cada revisão e as versões usadas nas avaliações.
- ADR-087 · Verificar que dois ativos com o mesmo símbolo em redes distintas não recebem preço por coincidência de símbolo.
- ADR-087 · Com preço manual válido em um workspace e automático disponível, conferir a prioridade local sem afetar outro workspace. Verificar o uso do automático quando a referência manual deixar de ser elegível.
- ADR-087 · Simular ausência de preço ou câmbio e verificar subtotais parciais, sem atribuir zero à posição ou recalcular liquidações.
- ADR-088 · Reenviar uma confirmação e verificar que existe apenas uma conta com o saldo inicial confirmado uma única vez.
- ADR-088 · Revogar uma permissão antes da retomada. Verificar que os dados restritos não aparecem e que a alteração correspondente é recusada.
- ADR-088 · Pular compartilhamento e cancelar a revisão. Verificar que nenhum convite foi enviado nem preferências temporárias foram aplicadas.
- ADR-089 · Recusar uma operação administrativa solicitada pelo MCP do usuário. Revogar o acesso a um documento durante uma tarefa e verificar que o resultado não revela o conteúdo.
- ADR-089 · Simular solicitações repetidas e troca de provedor. Verificar que os limites e a política de privacidade continuam ativos na rota alternativa.
- ADR-089 · Simular uma resposta com valor divergente do motor financeiro. Impedir a apresentação do valor incorreto e verificar que a auditoria registra motivo e versão sem reproduzir a conversa.
- ADR-090 · No exemplo de 10.000 respostas, 2.300 votos positivos e 200 negativos em respostas distintas, verificar 25% de participação e 92% de satisfação entre os votos.
- ADR-090 · Verificar que o painel não expõe comentários, conversas ou documentos privados e que o compartilhamento só inclui o trecho autorizado.
- ADR-090 · Avaliar positivamente uma prévia financeira e verificar que nenhum lançamento é efetivado. Avaliar negativamente um bloqueio e verificar que a regra continua em vigor até revisão autorizada.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0586** — Revisar backend/src/finance/modules/intelligence e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [ADR-086](../../adr/ADR-086.md) · [ARQ-06-ai](../../architecture/ARQ-06-ai.md) · [ADR-087](../../adr/ADR-087.md) · [ADR-088](../../adr/ADR-088.md) · [ADR-089](../../adr/ADR-089.md) · [ADR-090](../../adr/ADR-090.md) · [STRATEGY](../../ai/STRATEGY.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
