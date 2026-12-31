# UX-16 — Conferência de comprovantes após leitura automática

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Como conferir uma leitura incerta na [FEATURE 19](../features/FEATURE-19.md)? O [ADR-123](../adr/ADR-123.md) permite confirmar, corrigir ou adiar cada campo e consultar a fonte.

| Opção | Apresentação | Benefício e risco |
|---|---|---|
| A · Trecho sob demanda | Mostrar um botão para consultar a origem do campo. | Reduz o carregamento inicial. Exige uma ação extra a cada conferência. |
| B · Trecho junto ao campo | Ao revisar um campo, mostrar o trecho autorizado na mesma tela. | Facilita comparar os valores. Exige controlar o carregamento e proteger dados próximos ao trecho. |

![Revisão de uma leitura incerta de R$ 128,00 corrigida para R$ 123,00](16-comprovantes.png)

**Opção B aprovada em 31/12/2026.** O [exemplo fictício](16-comprovantes.svg) mostra a tela após a escolha de corrigir o valor. Preservar a leitura automática e o arquivo original. O usuário pode adiar a conferência sem aceitar o valor sugerido.

## Fluxo e contrato aprovados

- Consultar apenas a evidência do campo ativo pela [PB-34](../contracts/34-revisao-documental.md) e pela [PB-15](../contracts/15-consulta-documental.md). Revalidar espaço, versão, extração, permissões e [perfil documental](../ai/PROFILES.md). Mostrar a confiança quando disponível. Descartar respostas tardias ao mudar de campo.
- Com privacidade ativa, manter trecho e valores ocultos até revelação explícita. Abrir o [original](../adr/ADR-271.md) continua sendo uma ação separada. Se o recorte não for confiável, indicar a limitação e oferecer consulta autorizada à página. Não inventar conteúdo ausente.
- Permitir ampliação e operação pelo teclado. Identificar em texto o campo, a página, a incerteza e a origem. Ao perder acesso, retirar a evidência e os dados derivados.
- Salvar somente as decisões explícitas. Conferir correção parcial, reprocessamento, divergência com lançamento e cancelamento. Manter o cálculo financeiro no servidor e exigir confirmação própria para registrar ou alterar uma despesa.

**Histórico · 31/12/2026.** Aprovada a opção B. Com privacidade ativa, exigir revelação explícita do campo antes de carregar o recorte. Abrir o documento integral exige confirmação própria.
