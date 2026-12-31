# UX-13 — Meta vinculada a um projeto

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Quando o orçamento do [projeto](../features/FEATURE-15.md) difere do alvo da [meta](../features/FEATURE-14.md), como mostrar quanto já foi reservado e quanto falta? O vínculo opcional e os dois indicadores independentes seguem a [questão 10](../features/PENDING.md).

| Opção | Apresentação | Benefício e risco |
|---|---|---|
| A · Abas | Alternar entre progresso da meta e cobertura do projeto. | Ocupa menos espaço. O usuário pode atingir a meta sem perceber que ainda falta dinheiro para o projeto. |
| B · Indicadores juntos | Mostrar os dois percentuais e respectivos valores restantes na mesma tela. | Explicita a diferença. É preciso identificar a reserva compartilhada para evitar somar os valores. |

![Indicadores separados em abas ou apresentados juntos para a mesma viagem](13-meta-projeto.png)

**Opção B aprovada em 31/12/2026.** No [exemplo](13-meta-projeto.svg), R$ 8.000 representam 80% da meta de R$ 10.000 e cobrem 64% do orçamento de R$ 12.500. Faltam R$ 2.000 para a meta e R$ 4.500 para o projeto. As duas diferenças usam a mesma reserva e não devem ser somadas.

## Fluxo e contrato aprovados

- Em Planning, usar GetGoalProjectProgress por espaço, meta, projeto e data de referência. Verificar o vínculo e revalidar acesso às fontes conforme a [MD-12](../data-model/12-planejamento.md). Consultar Financial para as reservas. Não revelar nomes, vínculos ou totais sem autorização.
- Retornar valores de referência, montantes vinculados, percentuais e diferenças na mesma moeda e data. Tratar base zero ou indisponível sem inventar percentual. Identificar eventual insuficiência de cobertura das reservas conforme a [PB-33](../contracts/33-reservas.md).
- Recalcular a cobertura ao alterar o orçamento. Preservar o alvo e as reservas. Oferecer valores em texto, ocultação, navegação por teclado e leitura independente das cores das barras.
- Verificar meta atingida com projeto parcialmente coberto, orçamento alterado, perda de acesso e desvinculação sem movimentação financeira. Não duplicar reservas no consolidado.

A [UX-43](43-encerramento-projetos.md) preserva esta consulta após a conclusão das atividades do projeto. Não somar ou compensar automaticamente reservas e parcelas pendentes.

**Histórico · 31/12/2026.** Aprovada a opção B. Manter a consulta independente de cada recurso quando a comparação conjunta não estiver autorizada.
