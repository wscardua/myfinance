# SPEC-734 — Separação dos canais de atendimento

```yaml
{
  "id": "SPEC-734",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-234.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-235.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "ux"
  ],
  "tarefas": {
    "TASK-0734": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-234",
    "ADR-235"
  ],
  "requisitos": {
    "FR-001": "ADR-234 · O feedback sobre respostas serve para o administrador geral avaliar a qualidade do aplicativo e orientar ajustes nas respostas. O usuário continua podendo avaliar, alterar ou retirar o próprio voto, sinalizar um possível engano e controlar o compartilhamento de trechos.",
    "FR-002": "ADR-235 · Incluir a Central de Ajuda e Sugestões no aplicativo na V1.0. Integrar a área do usuário à administração da plataforma com filas e permissões separadas."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Feedback exclusivo do administrador geral e canais de atendimento separados.",
      "esperado": "Negar a leitura administrativa de indicadores, fila e avaliações ao suporte e ao administrador comum, inclusive por consulta direta. Confirmar que o autor mantém os controles do próprio voto."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Central de Ajuda e Sugestões integrada.",
      "esperado": "Enviar uma sugestão e abrir um chamado sem votar. Conferir os dois protocolos, o encaminhamento às filas corretas e a preservação dos indicadores de feedback."
    }
  },
  "arquiteturas": [
    "ARQ-10.61",
    "ARQ-10.62"
  ]
}
```

## Objetivo e limites

Verificar as decisões de separação dos canais de atendimento. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-234 · Como administrador geral, consultar os indicadores e tentar abrir um trecho sem autorização ou sem atribuição. Recusar a leitura do trecho em ambos os casos.
- ADR-234 · Enviar uma sugestão e pedir suporte sem votar. Conferir que os indicadores de feedback permanecem iguais e que nenhum chamado é gerado por um voto isolado.
- ADR-235 · Tentar consultar e responder a um chamado de outro membro do mesmo workspace usando o protocolo. Negar ambas as ações.
- ADR-235 · Responder pelo suporte e verificar o histórico do autor. Retirar a permissão de atendimento e negar novas consultas e respostas. Conferir que a permissão de atendimento por si só não permite consultar sugestões, avaliações ou dados financeiros privados.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0734** — Revisar backend/src/finance/modules/administration e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **ux** — Percorrer por teclado com zoom e leitor de tela. Conferir foco, rótulos, tema escuro e privacidade em carregamento, vazio, erro e confirmação.

Fontes · [ADR-234](../../adr/ADR-234.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-235](../../adr/ADR-235.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
