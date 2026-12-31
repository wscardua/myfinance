# SPEC-702 — Exportação autorizada e expiração

```yaml
{
  "id": "SPEC-702",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/adr/ADR-202.md",
    "docs/architecture/ARQ-10-security.md",
    "docs/adr/ADR-203.md",
    "docs/adr/ADR-204.md",
    "docs/adr/ADR-205.md",
    "docs/adr/ADR-206.md",
    "docs/adr/ADR-207.md",
    "docs/adr/ADR-208.md",
    "docs/adr/ADR-209.md",
    "docs/adr/ADR-210.md",
    "docs/architecture/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "security",
    "database"
  ],
  "tarefas": {
    "TASK-0702": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "ADR-202",
    "ADR-203",
    "ADR-204",
    "ADR-205",
    "ADR-206",
    "ADR-207",
    "ADR-208",
    "ADR-209",
    "ADR-210"
  ],
  "requisitos": {
    "FR-001": "ADR-202 · Na V1.0, permitir ao usuário solicitar uma exportação, escolhendo entre o conjunto integral de dados autorizados e uma seleção por categorias, recursos e períodos aplicáveis. Cada solicitação corresponde a um único workspace.",
    "FR-002": "ADR-203 · Na V1.0, para incluir um recurso de terceiro em um pacote integral ou seletivo, o servidor exige simultaneamente vínculo ativo com o workspace, papel que permita exportar recursos de terceiros, consulta vigente e autorização explícita do titular para aquele membro e recurso.",
    "FR-003": "ADR-204 · Na V1.0, distinguir no papel do membro do workspace a permissão de exportar recursos próprios e a de exportar recursos de terceiros. Em pacotes integrais e seletivos, o servidor e os workers verificam o vínculo ativo, a consulta vigente e a titularidade atual de cada recurso, conforme a REV-04.",
    "FR-004": "ADR-205 · Nas exportações integrais e seletivas, revalidar as permissões por recurso durante a geração e antes de liberar o download. Aplicar a REV-04 no servidor e nos workers.",
    "FR-005": "ADR-206 · Na V1.0, o usuário pode escolher CSV, JSON ou ambos na mesma exportação integral ou seletiva. Quando solicitar ambos, gerar as duas representações com os mesmos registros, valores e vínculos autorizados.",
    "FR-006": "ADR-207 · Na V1.0, reunir em um ZIP o conteúdo da exportação integral ou seletiva de um único workspace. Organizar os dados estruturados em pastas conforme os formatos escolhidos pelo usuário. Incluir na raiz um índice em texto com orientações de uso e um inventário em JSON com a versão do formato, os caminhos dos arquivos e as contagens de registros por conjunto.",
    "FR-007": "ADR-208 · Processar a exportação em segundo plano. Quando o ZIP estiver disponível, registrar um aviso privado no aplicativo e enviar ao e-mail verificado da conta uma mensagem orientando o solicitante a abrir a central de exportações.",
    "FR-008": "ADR-209 · Na V1.0, o prazo para iniciar o download do ZIP temporário é de 24 horas contadas do instante em que o pacote fica disponível na central de exportações. Exibir a data e a hora de expiração no aplicativo. O tempo de geração não consome o prazo e nem o envio do aviso nem os downloads alteram o vencimento.",
    "FR-009": "ADR-210 · Ao terminar o prazo de 24 horas, bloquear imediatamente novos downloads do ZIP. Permitir que uma transferência iniciada antes do vencimento e ainda ativa prossiga pela mesma conexão por até 15 minutos contados do vencimento. Não permitir reinício, retomada ou reconexão após o vencimento."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Verificar Exportação integral ou seletiva por workspace.",
      "esperado": "Na L09, usar um espaço pessoal e um familiar. Selecionar uma conta familiar e um período. Comparar resumo e pacote com os registros autorizados, excluindo outras contas, períodos e o espaço pessoal. Repetir nos dois modos com e sem seleção de anexos e conferir que um documento privado sem autorização permanece excluído mesmo quando vinculado a uma movimentação selecionada."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Verificar Autorização específica para exportar recursos de terceiros.",
      "esperado": "Na L09, repetir nos dois modos de exportação um cenário com dois membros que podem consultar o mesmo extrato e têm papel compatível. Autorizar apenas um a exportá-lo e verificar o resumo e o pacote de cada membro. Revogar apenas a exportação e conferir que a consulta permanece disponível, mas o extrato fica fora de novas exportações. Repetir com permissão de edição ou gestão de participantes, sem concessão específica, e verificar que nenhuma delas libera a exportação."
    },
    "CT-003": {
      "rev": 1,
      "cobre": [
        "FR-003"
      ],
      "acao": "Verificar Permissões separadas para exportar recursos próprios e de terceiros.",
      "esperado": "Na L09, selecionar uma conta própria e um comprovante de terceiro vinculado a ela. Com permissão apenas para recursos próprios, conferir que a conta pode ser exportada sem concessão adicional e que o comprovante permanece excluído mesmo se o terceiro concedeu autorização individual. Habilitar a permissão para terceiros e verificar que a inclusão ainda depende da consulta, da seleção explícita e da concessão vigente. Repetir com o proprietário do workspace como solicitante."
    },
    "CT-004": {
      "rev": 1,
      "cobre": [
        "FR-004"
      ],
      "acao": "Verificar Revisão da exportação após revogação de acesso.",
      "esperado": "Na L09, testar a revogação de exportação de um extrato de terceiro durante a geração e, separadamente, depois de gerar o arquivo e antes do download. Conferir que o pacote antigo permanece bloqueado, que o resumo mantém apenas a conta própria e os filtros originais e que outro arquivo só é gerado após confirmação. Repetir com revogação adicional, perda do vínculo e seleção vazia."
    },
    "CT-005": {
      "rev": 1,
      "cobre": [
        "FR-005"
      ],
      "acao": "Verificar Exportação de dados estruturados em CSV e JSON.",
      "esperado": "Na L09, exportar uma seleção nos dois formatos e comparar registros por identificador, referências, datas, moedas, taxas e valores decimais com os dados de origem. Incluir uma liquidação com taxa histórica diferente da atual, uma quantidade fracionária de criptoativo e uma previsão. Verificar a distinção entre previsto e realizado e a ausência de referências a arquivos sem autorização."
    },
    "CT-006": {
      "rev": 1,
      "cobre": [
        "FR-006"
      ],
      "acao": "Verificar Pacote ZIP com índice e inventário de exportação.",
      "esperado": "Na L09, comparar o inventário com os arquivos e registros de pedidos em CSV, JSON e ambos. Conferir que todas as referências autorizadas apontam para arquivos existentes. Testar um anexo associado a dois lançamentos e dois arquivos diferentes com o mesmo nome. Após revogar o acesso a um anexo, verificar que o novo ZIP não revela seus dados em nomes, referências, índices ou contagens."
    },
    "CT-007": {
      "rev": 1,
      "cobre": [
        "FR-007"
      ],
      "acao": "Verificar Entrega da exportação no aplicativo com aviso por e-mail.",
      "esperado": "Na L09, fechar o aplicativo durante a geração e conferir os dois avisos após a conclusão. Inspecionar o e-mail para verificar a ausência de conteúdo privado e de acesso direto ao ZIP. Tentar baixar com sessão encerrada e com outro membro do mesmo workspace. Conferir a recusa nos dois casos. Revogar a permissão sobre um item depois do aviso e verificar o bloqueio do pacote anterior e a apresentação do estado atualizado."
    },
    "CT-008": {
      "rev": 1,
      "cobre": [
        "FR-008"
      ],
      "acao": "Verificar Disponibilidade do ZIP por 24 horas e exclusão automática.",
      "esperado": "Na L09, simular geração demorada e aviso atrasado. Conferir a janela de 24 horas a partir da disponibilização, inclusive após vários downloads. Verificar a recusa de novos downloads no instante da expiração e após exclusão antecipada. Simular falha de limpeza, conferir o bloqueio durante as novas tentativas e verificar que a remoção final afeta somente o ZIP temporário."
    },
    "CT-009": {
      "rev": 1,
      "cobre": [
        "FR-009"
      ],
      "acao": "Verificar Tolerância para download em andamento no vencimento do ZIP.",
      "esperado": "Na L09, simular um pacote disponibilizado às 10h e uma transferência iniciada às 9h59 do dia seguinte no mesmo fuso, sem mudança de horário. Às 10h, recusar novos downloads. Verificar a conclusão pela mesma conexão antes das 10h15 e, em outro cenário, a interrupção às 10h15. Testar queda e tentativa de reconexão, exclusão pelo solicitante, encerramento de sessão e revogação durante a tolerância. Conferir a limpeza em cada caso."
    }
  },
  "arquiteturas": [
    "ARQ-10.29",
    "ARQ-10.30",
    "ARQ-10.31",
    "ARQ-10.32",
    "ARQ-10.33",
    "ARQ-10.34",
    "ARQ-10.35",
    "ARQ-10.36",
    "ARQ-10.37"
  ]
}
```

## Objetivo e limites

Verificar as decisões de exportação autorizada e expiração. O aceite incide sobre os componentes que utilizam estas decisões, sem ampliar o escopo da versão.

## Fluxo e invariantes

Cada requisito remete ao ADR indicado. Tratar verificações e exemplos como casos de teste propostos. Em conflito, seguir a decisão sucessora indicada na fonte.



## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0702** — Revisar backend/src/finance/modules/identity e seus consumidores públicos. Associar cada verificação ao CT do respectivo ADR e repetir após alteração do componente.

- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.
- **database** — Migrar em PostgreSQL isolado com papel próprio. Reutilizar a conexão como aplicação, alternando A e B. Verificar RLS e referências compostas onde houver workspace.

Fontes · [ADR-202](../../adr/ADR-202.md) · [ARQ-10-security](../../architecture/ARQ-10-security.md) · [ADR-203](../../adr/ADR-203.md) · [ADR-204](../../adr/ADR-204.md) · [ADR-205](../../adr/ADR-205.md) · [ADR-206](../../adr/ADR-206.md) · [ADR-207](../../adr/ADR-207.md) · [ADR-208](../../adr/ADR-208.md) · [ADR-209](../../adr/ADR-209.md) · [ADR-210](../../adr/ADR-210.md) · [REVIEW](../../architecture/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
