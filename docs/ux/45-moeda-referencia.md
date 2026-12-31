# UX-45 — Alteração da moeda de referência

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de produto

Quando faltarem cotações para consolidar os saldos atuais, o responsável autorizado pode mudar a moeda de referência do espaço? A consulta individual em outra moeda continua disponível conforme o [ADR-035](../adr/ADR-035.md).

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Exigir cobertura completa no corte atual | Bloquear a mudança até obter as taxas necessárias para os saldos do escopo autorizado. | Evita iniciar com saldo parcial nesse escopo. Uma única taxa ausente pode impedir a mudança. |
| B · Permitir após revisão | Mostrar a cobertura, as posições sem conversão e o subtotal antes de confirmar. | Permite mudar mesmo com lacunas. Exige identificar claramente os resultados incompletos em cada consulta. |

**Opção B aprovada em 31/12/2026.** Aplicar o tratamento de lacunas do [ADR-036](../adr/ADR-036.md) também à prévia. Permitir consultar a moeda sem alterar o padrão ou [informar uma cotação](36-cotacoes-manuais.md) quando autorizado.

## Fluxo aprovado

- Distinguir a consulta pessoal da mudança para todo o espaço. Mostrar referência atual, nova moeda habilitada, data e alcance da prévia. Calcular no servidor apenas com recursos autorizados, sem revelar lacunas de terceiros.
- Identificar subtotais parciais e taxas defasadas. Se nenhuma posição puder ser convertida, exibir “Total indisponível”. Exigir confirmação explícita após o aviso. Revalidar acesso, versão e cobertura antes de gravar.
- Manter saldos nativos, liquidações, metas, projetos e orçamentos nas moedas originais. Aplicar o critério de cada indicador às novas consultas. Preservar análises anteriores e renovar a revisão das propostas afetadas conforme a [PB-17](../contracts/17-configuracao.md).

A [PB-31](../contracts/31-cotacoes.md) define a prévia e a confirmação. A [MD-08](../data-model/08-cotacoes.md) separa a preferência vigente do histórico e das prévias temporárias. Se a revisão ficar desatualizada, reapresentar a cobertura antes de aceitar nova confirmação. Após perda de conexão, recuperar o resultado da mesma intenção.

## Exemplo fictício

Ao trocar BRL por USD, há US$ 100 e R$ 500 sem cotação aplicável para USD. A prévia mostra “Subtotal parcial de US$ 100” e “R$ 500 sem conversão”. A opção A exige resolver a lacuna antes da troca. A opção B permite confirmar com o aviso. Nenhuma opção movimenta as contas.
