# SPEC-231 — PB-31 · Validação de cotações públicas atípicas

```yaml
{
  "id": "SPEC-231",
  "versao": "0.1.0",
  "estado": "rascunho",
  "entrega": "Transversal",
  "fontes": [
    "docs/contracts/31-cotacoes.md",
    "docs/adr/ADR-036.md",
    "docs/adr/ADR-086.md",
    "docs/adr/ADR-087.md",
    "docs/adr/ADR-149.md",
    "docs/data-model/08-cotacoes.md",
    "docs/contracts/01-gravacoes.md",
    "docs/contracts/06-operacoes.md",
    "docs/contracts/17-configuracao.md",
    "docs/ux/26-consultas-cotacoes.md",
    "docs/ux/36-cotacoes-manuais.md",
    "docs/ux/45-moeda-referencia.md",
    "docs/contracts/REVIEW.md",
    "docs/roadmap/BACKLOG.md"
  ],
  "relacoes": [],
  "extensoes": [
    "contracts",
    "security"
  ],
  "tarefas": {
    "TASK-0231": "planejada"
  },
  "pendencias": [],
  "decisoes": [
    "PB-31"
  ],
  "requisitos": {
    "FR-001": "Financial compara a observação com outra fonte independente já autorizada. Se os dados forem comparáveis e concordarem dentro da tolerância aprovada, liberar a observação original. Nos demais casos, pedir revisão ao administrador geral.",
    "FR-002": "Verificar o limite da decisão PB-31."
  },
  "cenarios": {
    "CT-001": {
      "rev": 1,
      "cobre": [
        "FR-001"
      ],
      "acao": "Exercitar Validação de cotações públicas atípicas no caso autorizado da fonte, com dados sintéticos.",
      "esperado": "Restringir a conferência automática a fontes com licença, independência, orçamento e limites verificados. Reutilizar uma observação elegível já coletada quando possível. Se faltar política válida, fonte independente ou capacidade autorizada, manter pendente para revisão. Fontes, limites de variação, tolerância entre fontes e janela de comparação ainda precisam ser especificados. A decisão não autoriza contratação."
    },
    "CT-002": {
      "rev": 1,
      "cobre": [
        "FR-002"
      ],
      "acao": "Comparar cotação divergente.",
      "esperado": "Conferência não sobrescreve valores liquidados."
    }
  }
}
```

## Objetivo e limites

Verificar Validação de cotações públicas atípicas conforme a opção B. Aplicar o detalhamento da fonte apenas à operação em desenvolvimento. Exemplos ilustram o aceite.

## Fluxo e invariantes

Restringir a conferência automática a fontes com licença, independência, orçamento e limites verificados. Reutilizar uma observação elegível já coletada quando possível. Se faltar política válida, fonte independente ou capacidade autorizada, manter pendente para revisão. Fontes, limites de variação, tolerância entre fontes e janela de comparação ainda precisam ser especificados. A decisão não autoriza contratação.

Exigir mesmo instrumento, rede aplicável, unidade, moeda, sentido do par, finalidade e referência temporal comparável. Duas APIs com a mesma origem de dados não constituem confirmação independente. Divergência de identidade, inconsistência de unidade ou preço inválido impede liberação automática.

**Amostra de mensagens da referência**

- PreviewManualQuote · 1 · workspace_id string UUID, 2 · base_currency string ou 3 · asset_id string UUID em seleção exclusiva, 4 · quote_currency string, 5 · unit string, 6 · purpose enum, 7 · rate string decimal, 8 · source string, 9 · reference_at Timestamp, 10 · valid_from Timestamp e 11 · valid_until Timestamp opcional · Validar valor positivo finito, precisão, unidade, sentido do par ou identidade e rede do ativo confirmado. Não aceitar taxas de liquidação neste método.
- ManualQuoteSegment · 1 · start Timestamp, 2 · end Timestamp opcional, 3 · rate string decimal, 4 · reference_at Timestamp, 5 · source string, 6 · quote_id string UUID e 7 · version int64 positiva opcionais em conjunto · Início inclusivo e fim exclusivo. Identificar cada referência existente. A proposta ainda não publicada não recebe identificador de observação.
- ManualQuotePreview · 1 · preview_id string UUID, 2 · expires_at Timestamp, 3 · before e 4 · after listas de ManualQuoteSegment, 5 · warnings lista de códigos e 6 · can_confirm bool · Comparar o intervalo proposto e os trechos preservados. Mostrar o impacto apenas em avaliações autorizadas. Não divulgar referências sem acesso.

## Aceite e dados sintéticos

Execute cada CT isoladamente, com dados fictícios e estado inicial restaurado. Simule apenas dependências externas ao alvo. Registre a revisão, o comando e a diferença entre o resultado esperado e o observado. Descarte os dados de teste ao final.

## Impacto e execução

**TASK-0231** — Conferir contracts/proto, adaptador gRPC do domínio e clientes gerados com o mapa de cobertura. Testar o pedido válido, presença dos campos, erro e retomada na mesma versão.

- **contracts** — Conferir tags, tipos, presença e códigos de erro nas PB vinculadas. Validar geração Buf e compatibilidade com o consumidor anterior. Reservar números removidos.
- **security** — Revalidar identidade, escopo e recurso no servidor a cada leitura, escrita e retomada. Repetir com acesso revogado e verificar que o retorno não revela conteúdo privado.

Fontes · [31-cotacoes](../../contracts/31-cotacoes.md) · [ADR-036](../../adr/ADR-036.md) · [ADR-086](../../adr/ADR-086.md) · [ADR-087](../../adr/ADR-087.md) · [ADR-149](../../adr/ADR-149.md) · [08-cotacoes](../../data-model/08-cotacoes.md) · [01-gravacoes](../../contracts/01-gravacoes.md) · [06-operacoes](../../contracts/06-operacoes.md) · [17-configuracao](../../contracts/17-configuracao.md) · [26-consultas-cotacoes](../../ux/26-consultas-cotacoes.md) · [36-cotacoes-manuais](../../ux/36-cotacoes-manuais.md) · [45-moeda-referencia](../../ux/45-moeda-referencia.md) · [REVIEW](../../contracts/REVIEW.md) · [BACKLOG](../../roadmap/BACKLOG.md)

## Alteração atual e histórico

0.1.0 · 31/12/2026 · Primeiro recorte documental. CTs em revisão 1, sem execução.
