# MD-07 — Posições de criptoativos por carteira

**Opção B aprovada** · v1.8 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

A [FEATURE 32](../features/FEATURE-32.md) acompanha criptoativos sem custódia. Manter [carteiras independentes](../adr/ADR-050.md) por local de guarda, sem solicitar ou guardar chaves privadas ou frases de recuperação. O [catálogo do workspace](../adr/ADR-049.md) distingue rede e identidade de cada ativo. Símbolos iguais não autorizam agrupamento.

O [ADR-055](../adr/ADR-055.md) mantém partidas auxiliares de quantidade vinculadas à mesma operação financeira. Elas são a fonte oficial das posições. O preço de mercado e o custo de aquisição não alteram a quantidade.

## Decisão estrutural

| Opção | Consulta da quantidade atual | Consequência |
|---|---|---|
| A · Sob demanda | Somar as partidas válidas da carteira e do ativo a cada consulta. | Simplifica a gravação. O trabalho de leitura cresce com o histórico. |
| B · Posição atualizada na gravação | Manter uma posição por workspace, carteira e ativo na mesma transação das partidas. | Evita percorrer o histórico em toda consulta atual. Exige controlar concorrência, reprocessamento e reconstrução. |

## Decisão aprovada · 30/12/2026

**Opção B.** Atualizar a quantidade atual por workspace, carteira e ativo na mesma transação das partidas auxiliares. Seguir o padrão dos [saldos monetários](05-contas.md) com estruturas próprias para quantidades. Consultar o histórico pelas partidas até o corte solicitado. Preservar a identidade e a escala da operação original. Conferir posições reconstruídas e materializadas sob o mesmo corte conforme a [revisão da ARQ-05](../architecture/ARQ-05-review.md).

### Recorte físico aprovado

Financial mantém as tabelas no schema financial. Todas exigem workspace_id UUID e seguem a [MD-01](01-chaves.md). Entidades com identidade própria têm id UUID como chave primária. Referências incluem o workspace. Aplicar a [MD-06](06-precisao.md) a quantidades e taxas.

| Tabela | Campos principais | Integridade e consulta |
|---|---|---|
| crypto_wallets | name TEXT, kind TEXT, institution_id UUID opcional, visibility TEXT, included BOOLEAN, version BIGINT, archived_at TIMESTAMPTZ opcional | Respeitar a [seleção de consulta](02-acesso.md) e preservar o histórico ao arquivar. |
| crypto_assets | network TEXT, asset_key TEXT, symbol TEXT, version BIGINT positiva, scale_policy_version BIGINT positiva | Unicidade por workspace, rede e identificador canônico do protocolo. Manter identidade ambígua em revisão fora das somas. |
| crypto_facts | operation_id UUID, version BIGINT positiva, kind TEXT, recorded_at TIMESTAMPTZ | Unicidade por workspace, operação e versão confirmada. Vincular evidências e lançamentos no mesmo workspace conforme a [PB-11](../contracts/11-movimentacoes.md). |
| crypto_entries | operation_id UUID, effective_date DATE, recorded_at TIMESTAMPTZ, reversal_of_id UUID opcional | Referenciar [operations](04-lancamentos.md) e o lançamento auxiliar original nas reversões. Indexar por workspace e operação. |
| crypto_postings | entry_id UUID, asset_id UUID, wallet_id UUID opcional, kind TEXT, quantity NUMERIC, policy_version BIGINT | Quantidade com sinal, finita e não nula nem zero. Exigir carteira nas partidas de posição. Identificar contrapartidas, taxas e trânsito separadamente. Indexar por workspace, carteira e ativo e por workspace, lançamento e ativo. |
| crypto_positions | wallet_id UUID, asset_id UUID, quantity NUMERIC, version BIGINT | Chave primária composta por workspace, carteira e ativo. A linha é derivada e reconstruível. Valor monetário de mercado calculado à parte. |

- Na [UX-37](../ux/37-cadastro-cripto.md), permitir carteiras distintas na mesma instituição. Resolver a identidade canônica antes de gravar o ativo confirmado. Reutilizar o ativo existente do espaço após conferir acesso. Preservar a escala validada conforme o [ADR-051](../adr/ADR-051.md). Não materializar uma posição a partir do cadastro ou da escolha de fonte. O vínculo de preço segue a [MD-08](08-cotacoes.md).
- Balancear cada lançamento auxiliar por ativo. Verificar também a correspondência econômica com os efeitos monetários. Atualizar todas as posições afetadas atomicamente. Falha em qualquer efeito reverte o conjunto. Repetir a [mesma intenção](../adr/ADR-044.md) não duplica quantidades.
- Na [UX-14](../ux/14-criptoativos.md), derivar os dois agrupamentos das mesmas referências de posição e das partidas autorizadas no corte. Não duplicar posições nem atribuir trânsito à disponibilidade das carteiras.
- Separar [taxas e trânsito](../adr/ADR-053.md). Consolidar somente posições autorizadas e selecionadas. Contar o principal em trânsito uma vez, fora do disponível. Excluir contrapartidas técnicas. Revalidar permissões em workers e totais derivados conforme a [REV-04](../architecture/REVIEW.md).
- Aplicar a [RN-01.03](../business-rules/01-nucleo-financeiro.md) à avaliação patrimonial. Selecionar as referências conforme a [MD-08](08-cotacoes.md). Uma cotação ausente não apaga a quantidade. Uma nova cotação não altera partidas, saldos bancários ou quantidades.

A [PB-10](../contracts/10-carteira.md) entrega o resumo e a primeira página juntos. Manter o mesmo corte e as mesmas versões de posições, preços e câmbio nas páginas seguintes. Revalidar todo o escopo autorizado a cada consulta. Atualizar a carteira inicia outra avaliação.

**Arquivamento · [PB-25](../contracts/25-arquivamento.md).** Bloquear o arquivamento se houver quantidade diferente de zero em qualquer ativo, mesmo sem cotação, ou movimentação pendente, inclusive em trânsito.

A [PB-38](../contracts/38-abertura-cripto.md) acrescenta crypto_openings com id UUID primário, referências no mesmo workspace à carteira, ao ativo e à operação, data DATE e versão BIGINT positiva. Garantir unicidade por workspace, carteira e ativo para a abertura vigente. Em crypto_opening_previews, associar a escolha e as versões ao usuário e ao workspace, com expiração TIMESTAMPTZ indexada. As quantidades permanecem nas partidas. Um residual zero encerra a abertura anterior sem criar uma partida zerada.

### Verificações previstas

Com 0,0500 BTC na origem e zero no destino, debitar 0,0200 BTC incluindo 0,0001 BTC de taxa. Antes do crédito, há 0,0300 BTC na origem e 0,0199 BTC em trânsito. Após o crédito, a posição conjunta é 0,0499 BTC e o trânsito zera. A soma da origem com o trânsito antes do crédito também é 0,0499 BTC. Reprocessar o crédito não altera o resultado.

Em uma correção retroativa, preservar o original, registrar a [reversão vinculada](../adr/ADR-024.md) e comparar a posição atual com a reconstrução no mesmo corte. Conferir gravações concorrentes. Se a taxa for paga em outro ativo, descontá-la apenas da posição desse ativo na carteira pagadora. Medir leituras e escritas conforme [L13](../architecture/GAPS.md) antes de concluir sobre desempenho.
