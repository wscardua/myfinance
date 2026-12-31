# UX-37 — Cadastro de carteiras, ativos e fontes de preço

**Opção B aprovada** · v1.1 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de produto

Como conectar um ativo confirmado da [carteira](../features/FEATURE-32.md) ao identificador de uma fonte de preços habilitada? O cadastro manual continua disponível nas duas opções. Um símbolo igual não comprova a identidade de um ativo.

| Opção | Escolha da referência | Benefício e risco |
|---|---|---|
| A · Busca manual | O usuário procura o instrumento na fonte e confirma o identificador compatível. | Simplifica o cadastro técnico, mas exige conhecer os identificadores de cada provedor. |
| B · Sugestão com confirmação | O sistema procura correspondências no catálogo autorizado e mostra rede e identificadores lado a lado. O usuário confirma o vínculo. | Reduz a pesquisa manual. Exige identificar dados incompletos e impedir associações ambíguas. |

**Opção B aprovada em 31/12/2026.** Reunir cadastro da carteira, identificação do ativo e escolha opcional da referência de preço no mesmo fluxo. Permitir concluir sem fonte automática. Usar os dados de catálogo já autorizados, sem contratar provedores ou ampliar a frequência de coleta.

## Fluxo aprovado

1. Informar nome e tipo da [carteira](../adr/ADR-050.md). Instituição opcional. Manter permissões por recurso e permitir carteiras distintas na mesma corretora. Não pedir chave privada, frase de recuperação ou endereço pessoal para consultar preços.
2. Reutilizar ou cadastrar o ativo no [catálogo do espaço](../adr/ADR-049.md). Conferir a rede e o identificador nativo ou do contrato conforme o protocolo. As redes de saque oferecidas pela corretora não identificam a posição. Manter registros ambíguos em revisão, fora da consolidação automática.
3. Para ativo confirmado, mostrar a fonte, o identificador público, a unidade e a rede aplicável. Se a fonte não permitir identificar inequivocamente o ativo, não vincular. Permitir pesquisa manual com as mesmas validações. Não enviar posições, saldos ou identificadores privados ao provedor.
4. Explicar que o vínculo é do ativo no espaço e pode afetar avaliações de várias carteiras. Não revelar carteiras de terceiros. Exigir autorização específica, revalidar versões e registrar a vigência na [MD-08](../data-model/08-cotacoes.md). Preservar avaliações históricas e a prioridade da [referência manual válida](36-cotacoes-manuais.md).
5. Sem fonte elegível, manter a quantidade confirmada, permitir preço manual e sinalizar a avaliação parcial quando faltar preço. Registrar a [posição inicial](../contracts/38-abertura-cripto.md) separadamente. Vincular uma fonte não cria movimentação nem altera a quantidade.

A [PB-23](../contracts/23-cadastros.md) detalha o cadastro e a confirmação do vínculo. A [MD-07](../data-model/07-criptoativos.md) preserva identidades e posições separadas do mapeamento da fonte.

## Exemplo fictício

Dois tokens usam o símbolo ABC em redes distintas. A fonte identifica apenas o contrato da rede 1. Sugerir o vínculo somente para o token correspondente da rede 1. Manter o ativo confirmado da rede 2 sem essa fonte. Verificar também contratos distintos na mesma rede, perda de permissão durante a confirmação e vínculo já existente em outra carteira do mesmo espaço.
