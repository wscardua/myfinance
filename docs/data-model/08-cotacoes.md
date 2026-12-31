# MD-08 — Cotações públicas e privadas

**Opção B aprovada** · v1.6 · 31/12/2026 · [Etapa 7](INDEX.md)

## Base aprovada

O [ADR-031](../adr/ADR-031.md) permite compartilhar referências públicas quando a licença autoriza e exige isolar entradas privadas. O [ADR-087](../adr/ADR-087.md) atribui a configuração à administração, o agendamento diário configurável a Automation e a validação a Financial. A coleta consulta APIs autorizadas sem transmitir posições, saldos ou identificadores privados de carteiras. O agente administrativo pode supervisionar a rotina, sem publicar preços por conta própria.

## Decisão estrutural

| Opção | Organização | Consequência |
|---|---|---|
| A · Histórico por workspace | Registrar cada cotação utilizada no espaço correspondente, inclusive cópias de referências públicas permitidas. | Simplifica a consulta local, mas multiplica armazenamento e processamento de correções. |
| B · Histórico público compartilhado e histórico privado separado | Registrar uma vez cada versão pública permitida e manter as referências privadas em tabela com workspace obrigatório. | Evita copiar o histórico público. Exige mapear os ativos com precisão e combinar as fontes na consulta autorizada. |

## Decisão aprovada · 30/12/2026

**Opção B.** Registrar uma vez cada versão pública compartilhável e manter históricos privados separados por workspace. Classificar pelo direito de compartilhamento, independentemente do método de coleta. Uma referência automática de uso exclusivo fica no workspace autorizado. Uma entrada manual local nunca substitui a observação pública nem altera outro espaço.

### Recorte físico aprovado

Financial mantém as tabelas abaixo. Usar id UUID como chave primária, [referências compostas](01-chaves.md) no espaço e [precisão decimal](06-precisao.md) para preços e taxas.

| Tabela | Conteúdo | Integridade e consulta |
|---|---|---|
| financial.public_quotes | Observações públicas por fonte, identificador público do instrumento, moeda de cotação e versão | Sem dados privados. Identificar a direção do par cambial ou o ativo e a rede. Restringir escrita à coleta autorizada. |
| financial.workspace_quotes | Observações manuais e automáticas privadas, com workspace_id UUID obrigatório | Aplicar RLS e permissões no servidor. Registrar autoria nas entradas manuais. Referenciar o ativo local no mesmo workspace ou identificar o par cambial. |
| financial.crypto_quote_mappings | workspace_id UUID, asset_id UUID, fonte, identificador público, versão e vigência | Mapear o [ativo local confirmado](../adr/ADR-049.md) pelo identificador inequívoco da fonte e pela rede aplicável. Impedir mapeamentos simultâneos conflitantes e preservar o histórico. |

Em cada histórico, registrar valor NUMERIC finito positivo, unidade, finalidade, origem, vigência, instantes de referência, coleta quando aplicável e conhecimento em TIMESTAMPTZ. Identificar unicamente cada revisão da observação dentro do escopo e da fonte. Repetir uma coleta não duplica a mesma revisão. Uma correção acrescenta versão. Indexar pelo escopo aplicável, instrumento, moeda, fonte e instantes de referência e conhecimento para reconstruir avaliações.

A [PB-31](../contracts/31-cotacoes.md) acrescenta financial.public_quote_reviews. Preservar referências às observações originais, política, versão, estado, motivo, responsável e instante da decisão. Indexar pendências por estado e data. A elegibilidade começa na liberação, mantendo o instante original de referência para verificar defasagem. Nunca usar a aprovação para renovar a idade de um preço.

### Vigências manuais · [UX-36](../ux/36-cotacoes-manuais.md) aprovada em 31/12/2026

- Em financial.manual_quote_intervals, manter id, workspace_id e quote_id UUID, chave de escopo normalizada, início de vigência e de conhecimento TIMESTAMPTZ, fins exclusivos opcionais TIMESTAMPTZ, revisão BIGINT positiva e autor UUID. Referenciar a revisão manual de workspace_quotes no mesmo espaço. O escopo inclui instrumento inequívoco, rede aplicável, sentido, moeda, unidade e finalidade. Uma fonte diferente não elimina o conflito entre duas referências manuais para o mesmo uso.
- Impedir intervalos vazios ou invertidos e sobreposição simultânea em vigência e conhecimento no mesmo espaço e escopo. Indexar por espaço, escopo e intervalos. Ao confirmar, encerrar o conhecimento dos segmentos afetados e publicar os novos segmentos no mesmo instante do servidor. Para as partes preservadas, reutilizar a observação original com a mesma fonte, autoria e instante de referência. Não copiar o preço como nova observação de mercado.
- Em financial.manual_quote_previews, manter id, workspace_id e user_id UUID, escopo, proposta, limites, versões afetadas e expires_at TIMESTAMPTZ indexado. Aplicar isolamento por espaço e autorização por recurso às duas tabelas. Descartar prévias vencidas sem apagar revisões históricas.

### Vínculo com a fonte · [UX-37](../ux/37-cadastro-cripto.md) aprovada em 31/12/2026

Em financial.crypto_quote_mappings, guardar também unidade, versão do catálogo e autor da confirmação. Exigir versões positivas, início de vigência e instante de conhecimento TIMESTAMPTZ, fim exclusivo opcional e referência composta ao ativo no espaço. Impedir vigências conflitantes para o mesmo espaço, ativo, fonte e unidade. Registrar nova versão sem apagar a anterior. Reutilizar o vínculo vigente compatível entre carteiras sem armazenar seus saldos ou identificadores no mapeamento. As sugestões são transitórias e não selecionam preços por si mesmas.

### Seleção e verificações previstas

A [PB-10](../contracts/10-carteira.md) entrega o resumo e a primeira página juntos. Manter o mesmo corte e as mesmas versões de posições, preços e câmbio nas páginas seguintes. Revalidar todo o escopo autorizado a cada consulta. Atualizar a carteira inicia outra avaliação.

- Priorizar a referência manual válida e autorizada conforme [ADR-036](../adr/ADR-036.md) e [ADR-054](../adr/ADR-054.md). Preservar as versões de preço, mapeamento e câmbio usadas. Excluir referências posteriores à data de avaliação e versões conhecidas apenas após o corte de conhecimento. Manter taxas simuladas e de liquidação fora dos históricos de referência.
- Aplicar a [RN-01.03](../business-rules/01-nucleo-financeiro.md) para avaliação patrimonial. Dados defasados não disparam alertas. Uma nova avaliação não altera as [quantidades](07-criptoativos.md).
- Com taxa pública de R$ 5,20 por dólar e taxa manual elegível de R$ 5,15 apenas no espaço A, US$ 100 valem R$ 515 em A e R$ 520 em B. Se a fonte corrigir a taxa pública para R$ 5,22, uma nova avaliação elegível em B passa a R$ 522. A avaliação original em B permanece reproduzível por R$ 520. Em A, manter R$ 515 enquanto a referência manual for elegível.
- Não associar automaticamente dois tokens com o mesmo símbolo em redes diferentes. Não presumir paridade de stablecoins. Uma referência privada sem permissão não pode influenciar resultados de outro usuário.

A decisão não seleciona provedores nem autoriza contratação. Verificar licenças, cobertura, calendários e custos antes de habilitar cada fonte.

## Referência do espaço · [UX-45](../ux/45-moeda-referencia.md) · 31/12/2026

- financial.reference_currency_versions guarda workspace_id UUID, version BIGINT positiva, currency_code TEXT do catálogo, author_id UUID e confirmed_at TIMESTAMPTZ. Chave composta por espaço e versão. Serializar a evolução por espaço. A maior versão confirmada é a vigente. Preservar versões usadas em análises.
- financial.reference_currency_previews guarda id UUID, workspace_id e author_id UUID, versão de origem, moeda proposta, corte, referências versionadas das posições e taxas autorizadas, cobertura revisada e expires_at TIMESTAMPTZ indexado para descarte. Vincular a versão ao mesmo espaço. Restringir acesso ao autor ainda autorizado.

Na [PB-31](../contracts/31-cotacoes.md), registrar nova versão, auditoria, recibo e evento na mesma transação. Impedir segunda aplicação da prévia. O recibo sobrevive ao descarte. A consulta pessoal dispensa gravação da referência.
