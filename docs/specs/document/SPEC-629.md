# SPEC-629 — Reenvio, busca e contexto

```yaml
{
  "id": "SPEC-629",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-129.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/adr/ADR-130.md",
    "docs/adr/ADR-131.md",
    "docs/adr/ADR-132.md",
    "docs/adr/ADR-133.md",
    "docs/adr/ADR-134.md",
    "docs/adr/ADR-135.md",
    "docs/ai/PROFILES.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "ai",
    "database",
    "security",
    "async"
  ],
  "tarefas": {
    "TASK-0629": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-129",
    "ADR-130",
    "ADR-131",
    "ADR-132",
    "ADR-133",
    "ADR-134",
    "ADR-135"
  ],
  "requisitos": {
    "FR-001": "ADR-129 · Na consulta documental, agrupar as alterações explicitamente identificadas no contrato e nos aditivos vinculados pela cláusula ou pelo assunto consultado. Para cada alteração, apresentar o trecho anterior, a mudança, a data de efeito declarada e as respectivas fontes e páginas, quando disponíveis. Permitir abrir os originais autorizados.",
    "FR-002": "ADR-130 · Em um novo envio intencional, Documents verifica a identidade binária do arquivo completo. Quando existir uma correspondência que o usuário possa consultar no workspace atual, apresentar o aviso de duplicidade e oferecer três ações na gestão documental.",
    "FR-003": "ADR-131 · Documents pode associar versões de cadastros independentes ao mesmo objeto original imutável no Amazon S3 somente quando pertencerem ao mesmo workspace, a identidade binária integral estiver comprovada e as políticas de armazenamento e retenção forem compatíveis. Em caso de dúvida ou incompatibilidade, usar objetos separados. Manter o vínculo de cada versão lógica com o original no PostgreSQL conforme a ARQ-04.",
    "FR-004": "ADR-132 · Quando o arquivo enviado tiver conteúdo diferente de um documento existente, Documents pode sugerir que ele seja uma revisão daquele documento. Mostrar as evidências ao usuário autorizado e permitir adicionar como nova versão mediante confirmação explícita, criar um documento independente ou cancelar.",
    "FR-005": "ADR-133 · Permitir que um usuário autorizado indique explicitamente a versão de referência de um cadastro documental. Em consultas gerais, priorizar essa versão quando disponível e autorizada. Ao incluir uma revisão, preservar a referência anterior até que alguém autorizado escolha alterá-la.",
    "FR-006": "ADR-134 · Cada perfil documental define estratégias versionadas para combinar metadados, texto e similaridade semântica conforme o pedido.",
    "FR-007": "ADR-135 · Ao montar o contexto da consulta após a busca híbrida, incluir uma única vez a passagem comum a trechos autorizados quando os localizadores comprovarem que ela ocupa a mesma posição no mesmo cadastro, versão e geração de processamento. Preservar na ordem original todas as partes exclusivas, inclusive condições e exceções. Manter intactos o original e os trechos indexados."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Histórico de alterações contratuais por cláusula e assunto.",
      "esperado": "Consultar a evolução do valor mensal com aditivos de preço, prazo e cancelamento. Conferir que apenas mudanças de preço aparecem como alterações do valor e que cada uma remete à página correta."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Escolha do usuário ao reenviar um arquivo idêntico.",
      "esperado": "Enviar o mesmo PDF com outro nome e verificar as três ações. Enviar arquivos diferentes com o mesmo nome e conferir que o nome isolado não dispara o aviso."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Reutilização física de originais idênticos no mesmo workspace.",
      "esperado": "Criar duas cópias compatíveis no mesmo espaço. Alterar as permissões de uma, substituir seu arquivo e verificar que a outra mantém acesso ao conteúdo original, com histórico e resultados próprios."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Sugestão de nova versão documental com confirmação humana.",
      "esperado": "Enviar uma minuta revisada com o mesmo identificador e uma cláusula alterada. Confirmar duas vezes a mesma operação e conferir que há uma única nova versão e que o histórico anterior permanece disponível."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Escolha explícita da versão de referência para busca e RAG.",
      "esperado": "Marcar V3 como referência e incluir uma minuta V4. Conferir que a consulta geral prioriza V3. Consultar V4 e comparar V3 com V4, verificando as citações e a preservação da preferência."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Prioridades da busca híbrida por perfil e consulta.",
      "esperado": "Comparar as estratégias com prioridades fixas em casos em português, separando consultas exatas, conceituais, mistas e ambíguas. Medir qualidade, latência, impacto sob concorrência e custo conforme a REV-09 e os casos versionados."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Consolidação de trechos sobrepostos no contexto da IA.",
      "esperado": "Recuperar dois trechos que compartilham o fim de uma regra na página 4, com uma exceção exclusiva do segundo na página 5. Conferir a presença da regra uma vez, da exceção integral e das duas referências."
    }
  },
  "arquiteturas": [
    "ARQ-08.16",
    "ARQ-08.17",
    "ARQ-08.18",
    "ARQ-08.19",
    "ARQ-08.20",
    "ARQ-08.21",
    "ARQ-08.22"
  ]
}
```

## Objetivo e limites

Verificar as decisões de reenvio, busca e contexto. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-129 · Usar um aditivo assinado em dezembro com efeito declarado para fevereiro e outro sem data de efeito identificável. Conferir a distinção das datas e a indicação da incerteza.
- ADR-129 · Simular duas alterações conflitantes e revogar o acesso a uma das fontes antes da resposta. Verificar que os dados e vínculos restritos não aparecem e que a consulta preserva os registros financeiros.
- ADR-130 · Repetir a confirmação após perda de conexão. Conferir que apenas uma cópia foi criada e que editar suas tags ou permissões preserva as do cadastro anterior.
- ADR-130 · Testar um arquivo privado de outro membro e uma cópia em outro workspace. Conferir que a resposta equivale à de um envio sem correspondência visível. Revogar o acesso após o aviso e impedir a abertura do original.
- ADR-131 · Enviar o mesmo arquivo em espaços diferentes ou sob políticas incompatíveis. Conferir o uso de objetos distintos e a ausência de avisos sobre cadastros privados.
- ADR-131 · Concorrer a exclusão da última referência com a criação de outra e repetir a solicitação de exclusão. Conferir que o objeto é preservado enquanto houver dependência ou retenção aplicável.
- ADR-132 · Enviar um arquivo idêntico com outro nome, um aditivo e um contrato semelhante de outras partes. Verificar a distinção dos fluxos e a ausência de substituições automáticas.
- ADR-132 · Revogar a permissão de atualização após a sugestão. Conferir que a confirmação não altera o cadastro. Testar também cancelamento e criação de documento independente.
- ADR-133 · Remover o acesso à referência e oferecer várias alternativas autorizadas. Diante de ambiguidade, conferir o pedido de esclarecimento sem exposição de dados restritos.
- ADR-133 · Consultar um período afetado por um aditivo autorizado. Verificar que a resposta considera as datas de efeito e registra qualquer divergência ainda sem solução.
- ADR-134 · Conferir que um trecho muito semelhante de outro contrato ou de uma versão restrita não aparece em uma consulta filtrada. Verificar que a intenção conceitual não habilita busca vetorial no perfil provisório.
- ADR-135 · Repetir o teste com localizadores incertos, versões diferentes e gerações distintas. Confirmar que os trechos permanecem separados. Conferir também que duas linhas idênticas de um extrato em posições distintas continuam individualmente acessíveis.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0629** — Revisar backend/src/finance/modules/document e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [ADR-129](../../adr/ADR-129.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [ADR-130](../../adr/ADR-130.md) · [ADR-131](../../adr/ADR-131.md) · [ADR-132](../../adr/ADR-132.md) · [ADR-133](../../adr/ADR-133.md) · [ADR-134](../../adr/ADR-134.md) · [ADR-135](../../adr/ADR-135.md) · [PROFILES](../../ai/PROFILES.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
