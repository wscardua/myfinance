# UX-25 — Paleta compartilhada nos temas claro e escuro

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão visual

Que direção usar na [biblioteca compartilhada](../adr/ADR-237.md) do desktop e do portal administrativo? As duas opções preservam [Sistema como padrão](../adr/ADR-238.md) e as [cores por finalidade](../adr/ADR-240.md). A comparação mostra o mesmo recorte do [dashboard](03-dashboard.md) com valores fictícios já revelados.

![Grafite à esquerda e azul-marinho à direita nos dois temas](25-paleta.png)

**A · Grafite.** Os cinzas neutros deixam o azul concentrado nas ações. A identidade visual fica menos evidente nas telas com poucos controles.

**B · Azul-marinho.** Os fundos levemente azulados dão continuidade às telas já avaliadas. O fundo escuro pode diminuir a distinção das ações azuis. Usar um azul mais claro nos controles desse tema, com texto escuro.

**Opção B aprovada em 31/12/2026.** Adotar a paleta azul-marinho para os dois clientes. Manter os tons ajustáveis conforme os testes de legibilidade. [Fonte da comparação](25-paleta.svg).

## Paleta de referência aprovada

| Uso | Claro | Escuro |
|---|---|---|
| Fundo e superfície | #EAF1FA e #FFFFFF | #09182F e #112849 |
| Texto principal e auxiliar | #122949 e #455C78 | #F4F8FF e #BCCDE6 |
| Ação primária e texto do botão | #1855C5 e #FFFFFF | #8CBAFF e #09182F |
| Foco externo com espaço de separação e seleção ativa | #1855C5 | #8CBAFF |
| Positivo e sucesso | #08724F | #62E3B4 |
| Negativo, erro e ação destrutiva | #B42336 | #FF9AA9 |
| Aviso | #895000 | #FFD078 |
| Realizado e provável | #1855C5 e #7040BC | #8CBAFF e #CCA8FF |
| Otimista e pessimista | #006773 e #92400E | #63D9E5 e #FFC095 |

Manter sinal e moeda nos saldos. No [fluxo de caixa](../adr/ADR-241.md), usar linha contínua para o realizado e tracejada para o provável. Para os [cenários opcionais](../adr/ADR-242.md), usar traço e ponto para o otimista e pontos para o pessimista. Preservar legenda, marcador de referência, moeda, escala e tabela acessível. A figura compara cores e não especifica o gráfico.

Antes de concluir a validação visual, conferir foco, seleção, erros, avisos e confirmações nos dois clientes. Conferir também navegação por teclado, zoom, leitura em escala de cinza e séries sobrepostas. As cores do portal não alteram suas permissões.
