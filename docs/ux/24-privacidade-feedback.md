# UX-24 — Limites de divulgação do feedback da IA

**Pendente de aprovação** · v1.0 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de produto

Qual deve ser o número mínimo de pessoas distintas com votos vigentes para considerar um grupo elegível no [painel do administrador geral](20-feedback-ia.md)? A [PB-21](../contracts/21-feedback.md) exige definir limites antes da habilitação. As duas alternativas mantêm períodos fechados, relatórios predefinidos e análise de combinações identificáveis.

| Opção | Mínimo por grupo e período | Benefício e risco |
|---|---|---|
| A | 10 participantes distintos | Permite acompanhar funções com menor adesão mais cedo. Grupos menores exigem atenção especial à concentração dos votos. |
| B | 20 participantes distintos | Evita publicar indicadores de grupos de 10 a 19 pessoas. Pode atrasar a análise de funções pouco usadas no início da operação. |

![Exemplo de uma única funcionalidade com quinze participantes e sessenta votos](24-privacidade-feedback.png)

**Recomendação para validação · opção B.** No [exemplo fictício](24-privacidade-feedback.svg), 15 pessoas avaliaram 60 das 300 respostas e 45 votos foram positivos. Supondo as demais verificações satisfeitas, a opção A exibe o grupo e a B o omite. Como o exemplo contém um único grupo, a B deixa o relatório indisponível. Os limites são propostas iniciais de produto, sem validação empírica. O número mínimo isolado não garante anonimato.

## Aplicação proposta

- Contar no servidor cada usuário autenticado uma vez por grupo no período, mesmo que tenha avaliado várias respostas ou participado em vários espaços. Preservar o cálculo de satisfação e participação por votos da PB-21. O limite restringe a divulgação e não impede o usuário de votar, corrigir ou retirar uma avaliação.
- Aplicar o mínimo a cada grupo divulgado, inclusive motivos detalhados. Reavaliar concentração, possibilidade de identificação e dedução por diferenças entre versões, períodos, motivos e totais já publicados. Se a proteção não puder ser verificada, suprimir também os resultados relacionados.
- Não retornar identidades, contagem de pessoas, distância até o limite, comentários ou nomes de grupos protegidos. Manter os demais grupos seguros. Se nenhum puder ser divulgado, usar UNAVAILABLE e uma mensagem genérica. Não produzir números fictícios para substituir dados omitidos.
- Antes de habilitar o painel, validar com casos sintéticos no limite, imediatamente abaixo e acima, múltiplos votos da mesma pessoa, retirada de voto, domínio de um único participante e comparação entre relatórios. Preservar a restrição do [ADR-234](../adr/ADR-234.md). O compartilhamento de trechos continua sujeito a autorização própria.
