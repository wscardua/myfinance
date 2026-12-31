# SPEC-621 — Extração, correções e evidências

```yaml
{
  "id": "SPEC-621",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-121.md",
    "docs/architecture/ARQ-08-documents.md",
    "docs/adr/ADR-122.md",
    "docs/adr/ADR-123.md",
    "docs/adr/ADR-124.md",
    "docs/adr/ADR-125.md",
    "docs/adr/ADR-126.md",
    "docs/adr/ADR-127.md",
    "docs/adr/ADR-128.md",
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
    "TASK-0621": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-121",
    "ADR-122",
    "ADR-123",
    "ADR-124",
    "ADR-125",
    "ADR-126",
    "ADR-127",
    "ADR-128"
  ],
  "requisitos": {
    "FR-001": "ADR-121 · Após publicar uma atualização do acervo, preservar temporariamente a geração anterior do índice para permitir a restauração por um administrador autorizado. Enquanto estiver reservada para recuperação, mantê-la fora das consultas dos usuários. A reversão do perfil para novos processamentos e a recuperação do acervo publicado são operações distintas.",
    "FR-002": "ADR-122 · Documents avalia a qualidade e a cobertura da extração direta em cada página do PDF. Aplicar OCR apenas nas páginas que precisam de reconhecimento de texto, conforme critérios configuráveis e versionados por perfil documental.",
    "FR-003": "ADR-123 · Após o OCR seletivo, Documents mantém disponíveis os campos confiáveis e independentes. Isolar cada campo incerto e suspender os resultados que dependam dele, inclusive quando o dado aparece em texto recuperado pelo assistente. Se não for possível delimitar a incerteza, ampliar a revisão para a página afetada.",
    "FR-004": "ADR-124 · Ao reprocessar um documento, Documents mantém a correção humana como valor documental vigente quando comprovar a correspondência do documento, da versão original, da página, do trecho e do significado do campo. Uma pontuação de confiança maior do OCR não substitui a correção.",
    "FR-005": "ADR-125 · Documents combina partes de uma tabela quando a estrutura e o contexto do perfil documental sustentarem a continuidade. Se houver dúvida, manter as partes separadas e sinalizar a pendência para revisão autorizada.",
    "FR-006": "ADR-126 · Documents agrupa linhas consecutivas de uma tabela extensa em blocos para busca e RAG. Cada linha permanece acessível pelos campos estruturados, com o significado das colunas, os cabeçalhos e as referências de origem. O tamanho dos blocos é configurável e versionado por perfil documental.",
    "FR-007": "ADR-127 · Durante a indexação documental, Documents identifica referências explícitas entre cláusulas do mesmo documento e da mesma versão. Usar a numeração e a hierarquia do perfil documental para resolver destinos inequívocos. Preservar a origem, o destino e os localizadores de ambos.",
    "FR-008": "ADR-128 · Documents identifica possíveis relações entre um contrato e aditivos armazenados em arquivos distintos do mesmo workspace. Apresentar ao usuário autorizado a relação sugerida e as evidências que a sustentam. Permitir confirmar, escolher outro documento autorizado ou rejeitar. Salvar o vínculo somente após confirmação explícita, inclusive quando o usuário corrigir o destino."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Reversão documental com retenção temporária da geração anterior.",
      "esperado": "Restaurar uma geração compatível e conferir que cada documento aparece uma única vez, com citações da versão correta. Repetir a operação e concluir uma tarefa atrasada da geração rejeitada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar OCR seletivo por página em PDFs mistos.",
      "esperado": "Em um PDF fictício de 40 páginas com 35 páginas digitais completas e cinco digitalizadas, verificar que apenas cinco passam por OCR. A redução ilustrativa de 87,5% se refere à quantidade de páginas submetidas ao OCR."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Revisão por campo após leitura incerta no OCR.",
      "esperado": "Em uma nota fiscal com total ilegível, consultar fornecedor e data quando confiáveis. Verificar que o assistente indica a pendência ao ser consultado sobre o total e que a conferência dependente do valor fica suspensa."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Preservação de correções humanas no reprocessamento documental.",
      "esperado": "Reprocessar uma nota com leitura inicial de R$ 1.280,00, correção de R$ 1.230,00 e nova leitura de R$ 1.250,00. Com a mesma origem e o mesmo campo, conferir que R$ 1.230,00 permanece vigente, que a divergência aparece e que nenhum lançamento muda."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Reconstrução de tabelas por continuidade entre páginas.",
      "esperado": "Continuar um extrato em uma página sem cabeçalho e repetir o cabeçalho na página seguinte. Conferir o significado das colunas e a ausência de linhas financeiras criadas a partir de cabeçalhos."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Blocos de linhas com acesso individual em tabelas extensas.",
      "esperado": "Localizar uma compra pelo valor e pelo fornecedor em um bloco com outras movimentações. Conferir que a resposta cita a linha correta sem expor operações alheias ao pedido."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Referências explícitas entre cláusulas da mesma versão.",
      "esperado": "Em um contrato fictício, consultar a cláusula 8, que remete às exceções da 12 e às condições da 15. Conferir que as afirmações usam as referências pertinentes e abrem as páginas corretas."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Vínculos sugeridos entre contratos e aditivos com confirmação humana.",
      "esperado": "Apresentar dois contratos com o mesmo número e partes diferentes. Conferir as evidências, corrigir o destino e verificar que apenas o vínculo confirmado é salvo. Rejeitar outra sugestão e conferir que ela não cria relação."
    }
  },
  "arquiteturas": [
    "ARQ-08.08",
    "ARQ-08.09",
    "ARQ-08.10",
    "ARQ-08.11",
    "ARQ-08.12",
    "ARQ-08.13",
    "ARQ-08.14",
    "ARQ-08.15"
  ]
}
```

## Objetivo e limites

Verificar as decisões de extração, correções e evidências. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.

- ADR-121 · A MD-14 permite que gerações da mesma versão documental referenciem trechos e vetores imutáveis com compatibilidade comprovada. Restringir o reaproveitamento ao mesmo workspace e cadastro. Preservar a origem e verificar referências e retenção antes do descarte.
- ADR-121 · Excluir um documento, substituir outro e revogar o acesso a um terceiro depois da publicação. Verificar que a reversão não recupera conteúdo superado nem concede acesso revogado.
- ADR-121 · Simular uma geração expirada ou incompatível. Conferir o reprocessamento das fontes elegíveis e a preservação dos documentos independentes.
- ADR-122 · Combinar um cabeçalho digital com uma tabela digitalizada. Conferir um único cabeçalho e preservar duas linhas legítimas com o mesmo valor.
- ADR-122 · Intercalar uma página vazia, outra com texto corrompido e uma imagem pouco legível. Conferir a numeração das citações e a sinalização da leitura incerta.
- ADR-123 · Adiar e depois corrigir o total. Conferir que a leitura inicial continua rastreável, que os resultados dependentes são revalidados e que nenhum lançamento é alterado pela revisão.
- ADR-123 · Simular colunas desalinhadas sem delimitação confiável dos campos e conferir a revisão da página. Revogar o acesso antes de salvar e verificar que a decisão não é aplicada.
- ADR-124 · A MD-13 mantém identidade, permissões, versões e origem em colunas relacionais. Os campos variáveis em JSONB seguem o esquema versionado do perfil documental. Preservar as leituras automáticas e as revisões humanas separadamente.
- ADR-124 · Trocar a origem do campo de total para subtotal na mesma página. Conferir a suspensão do campo e dos resultados dependentes até a revisão.
- ADR-124 · Aplicar nova correção durante o processamento e verificar que a tarefa anterior não a substitui. Revogar o acesso antes de abrir o trecho e verificar que o conteúdo permanece protegido.
- ADR-125 · Reconstruir uma descrição que atravessa duas páginas e conferir as duas referências. Preservar duas compras distintas do mesmo valor em linhas consecutivas.
- ADR-125 · Trocar a conta mantendo as mesmas colunas e verificar a separação. Simular uma quebra ambígua e conferir que as partes aguardam revisão sem junção automática.
- ADR-126 · Consultar gastos de uma viagem presentes em blocos diferentes. Verificar as referências de cada linha usada e a preservação das duas páginas de uma descrição interrompida.
- ADR-126 · Alterar conta, moeda, tabela ou documento entre linhas consecutivas. Conferir que o bloco termina em cada limite. Revogar o acesso após a recuperação e verificar que trechos restritos não aparecem na resposta.
- ADR-127 · Fazer a cláusula 12 remeter de volta à 8 e verificar que a consulta termina sem repetir trechos. Repetir uma numeração em anexos distintos e conferir que um destino ambíguo permanece sem resolução.
- ADR-127 · Renumerar cláusulas em outra versão e verificar que a consulta não combina versões. Revogar o acesso antes da resposta e conferir que nenhuma informação restrita é exposta.
- ADR-128 · Revogar o acesso ao aditivo ou substituir sua versão antes da confirmação. Impedir a aplicação da proposta anterior e verificar que a consulta não expõe conteúdo restrito.
- ADR-128 · Enviar o contrato depois do aditivo. Consultar uma cláusula com período incerto e verificar que a resposta identifica as fontes sem presumir vigência pela ordem de envio.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0621** — Revisar backend/src/finance/modules/document e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **ai** — Usar fontes e perfis autorizados e respeitar cotas. Validar saídas no servidor. Sem provedor, manter o caminho manual. Uma proposta financeira só produz efeito após confirmação.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **async** — Revalidar o acesso também no worker. Interromper após o efeito e antes da confirmação. Retomar pela identidade da tarefa sem repetir efeitos confirmados.

Fontes · [ADR-121](../../adr/ADR-121.md) · [ARQ-08-documents](../../architecture/ARQ-08-documents.md) · [ADR-122](../../adr/ADR-122.md) · [ADR-123](../../adr/ADR-123.md) · [ADR-124](../../adr/ADR-124.md) · [ADR-125](../../adr/ADR-125.md) · [ADR-126](../../adr/ADR-126.md) · [ADR-127](../../adr/ADR-127.md) · [ADR-128](../../adr/ADR-128.md) · [PROFILES](../../ai/PROFILES.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
