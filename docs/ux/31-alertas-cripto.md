# UX-31 — Ativação de alertas de preço de criptoativos

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão sobre o primeiro aviso

A [FEATURE 24](../features/FEATURE-24.md) já prevê alertas opcionais por ativo, moeda e limite, sem repetir avisos enquanto a condição persistir. Se o último preço válido já atingir o limite quando o usuário ativar a regra, quando informar isso?

| Opção | Comportamento | Consequência |
|---|---|---|
| A · Próxima cotação | Começar a avaliar na próxima referência válida. | Evita avisos na ativação. A condição pode desaparecer até a próxima coleta. |
| B · Na ativação | Avaliar a última referência elegível ao salvar e informar se o limite já foi atingido. | Evita esperar a próxima coleta. Exige identificar o horário do preço para que o usuário entenda quando a condição foi observada. |

**Opção B aprovada em 31/12/2026.** Mostrar “Limite já atingido na última cotação” no aplicativo, com fonte, preço, moeda e horário. Somente ao visualizar os detalhes autorizados, aplicar a [leitura sincronizada](../contracts/37-alertas.md). Respeitar a [privacidade e as preferências de entrega](21-alertas.md). Não consultar o provedor novamente nem prometer acompanhamento em tempo real.

## Regras aprovadas

- Na criação, reativação ou alteração do ativo, moeda, direção ou limite, avaliar a referência elegível. Um simples reenvio da mesma gravação não cria nova ocorrência. Revalidar usuário, espaço e acesso à [carteira](../features/FEATURE-32.md).
- Usar a comparação decimal do motor financeiro na moeda da regra. Incluir igualdade nos limites superior e inferior. Sem preço ou câmbio válido, mostrar “Aguardando cotação válida”. Não usar a tolerância patrimonial, cotações [pendentes](../contracts/31-cotacoes.md) ou dados defasados.
- Na primeira avaliação válida que satisfaça a regra, gerar uma ocorrência. Repetições, leituras, dados ausentes e preços que permaneçam do mesmo lado não geram novo aviso. Uma cotação elegível fora da condição permite novo aviso quando ela voltar a ocorrer. Ignorar observações antigas que chegarem fora de ordem.
- Ao entregar ou abrir, verificar a versão da regra, a relevância e as permissões novamente. Suprimir entregas pendentes após desativação ou perda de acesso. Não executar ordens ou movimentações.

A [PB-37](../contracts/37-alertas.md) detalha a gravação, o controle de concorrência e a persistência. Reativar o espaço não retoma automaticamente as regras suspensas, conforme o [ADR-213](../adr/ADR-213.md).

## Exemplo fictício

Limite superior de R$ 100. Na ativação, o preço válido é R$ 105. A opção B informa a condição uma vez. Uma coleta ausente seguida de R$ 110 não gera repetição. Depois de R$ 98, uma referência de R$ 100 gera o segundo aviso. Conferir também o limite inferior, a concorrência entre ativação e coleta e a revogação antes da entrega.
