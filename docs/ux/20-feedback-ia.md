# UX-20 — Painel administrativo de feedback da IA

**Opção B aprovada** · v1.2 · 31/12/2026 · [Etapa 9](INDEX.md)

## Decisão de experiência

Qual relatório o administrador geral deve ver ao abrir “Feedback da IA” no [portal](../features/FEATURE-31.md)? O [ADR-234](../adr/ADR-234.md) reserva a análise administrativa exclusivamente a esse papel. O autor mantém o controle do próprio voto. Suporte e sugestões permanecem independentes.

| Opção | Abertura | Benefício e risco |
|---|---|---|
| A · Visão geral | Mostrar satisfação, participação e número de votos do período. | Resume o conjunto. Um bom resultado geral pode ocultar dificuldades numa funcionalidade. |
| B · Por funcionalidade | Exibir votos, participação e satisfação por função, com acesso à visão geral. | Ajuda a escolher o que investigar. Percentuais isolados podem distorcer a interpretação quando a participação varia. |

![Relatórios fictícios de satisfação geral e por funcionalidade](20-feedback-ia.png)

**Opção B aprovada em 31/12/2026.** No [exemplo fictício](20-feedback-ia.svg), a satisfação geral é de 88%. Em comprovantes, 150 dos 200 votos são positivos, e 20% das respostas receberam voto. A diferença orienta a investigação. Esses indicadores não medem diretamente a precisão da leitura automática.

## Fluxo aprovado e verificações futuras

- Usar GetFeedbackReport da [PB-21](../contracts/21-feedback.md) com relatórios predefinidos e períodos fechados. Revalidar o administrador geral em cada consulta. Exibir os indicadores calculados pelo servidor e diferenciar taxa indisponível de zero.
- Aplicar o mínimo de 20 participantes distintos por grupo e período fechado da [UX-24](24-privacidade-feedback.md). Omitir também totais ou comparações que permitam reconstruir grupos protegidos. Não fornecer filtros pessoais, comentários ou conversas na tabela.
- Manter a comparação de versões acessível em ambas as opções. Ajustes de respostas exigem [testes versionados](../adr/ADR-058.md) e aprovação administrativa. Votos não alteram automaticamente as respostas.
- Conferir navegação por teclado, leitura dos cabeçalhos, período sem votos, grupo protegido, consulta por administrador comum e perda de autorização durante a troca de relatório.

**Histórico · 31/12/2026.** Aprovada a opção B. A visão geral permanece acessível. Os números da figura são ilustrativos e não definem os limites de divulgação.
