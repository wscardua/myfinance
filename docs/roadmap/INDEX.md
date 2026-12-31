# Etapa 10 — Roadmap, backlog e critérios de aceite

**Sequência aprovada · encerramento aprovado** · v1.2 · 31/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

A [revisão da etapa 9](../ux/REVIEW.md) autoriza planejar entregas e completar a especificação antes de implementar cada operação. O [backlog](BACKLOG.md) distribui as 29 funcionalidades da V1.0, as dependências e as verificações propostas. As versões indicam ordem de trabalho. Datas, esforço e disponibilidade pública permanecem indefinidos.

## Primeira decisão — Quando validar o primeiro saldo?

A [REV-11](../architecture/REVIEW.md) aprovou entregas incrementais e deixou a sequência preliminar. Ambas as opções incluem autenticação, autorização por recurso, isolamento, auditoria, administração, CI local e testes desde a V0.1.

| Opção | V0.1 | Consequência |
|---|---|---|
| A · Manter a sequência preliminar | Validar acesso, espaço pessoal e administração. Iniciar movimentações na V0.2. | Reduz o escopo inicial. Adia a validação conjunta do desktop, contratos, persistência e livro financeiro. |
| B · Antecipar o primeiro saldo | Acrescentar uma conta em BRL, abertura, despesa manual e consulta do saldo. | Expõe cedo problemas de consistência e repetição de operações. Exige detalhar uma parte do motor e dos cadastros já na primeira entrega. |

**Opção B aprovada em 31/12/2026.** Limitar a antecipação ao cenário descrito no [primeiro fluxo](BACKLOG.md). Usar moeda explícita e precisão decimal desde o início. Manter as conversões e os demais tipos de operação na V0.2. A conta em BRL é o cenário de aceite inicial, sem limitar o modelo multimoedas.

## Sequência aprovada

| Versão | Resultado observável | Dependência principal |
|---|---|---|
| V0.1 | Entrar no espaço pessoal, registrar uma despesa e conferir o saldo. Administrar acessos pelo portal. | Identidade, contratos comuns, cadastros mínimos e livro financeiro. |
| V0.2 | Acompanhar contas, transferências, dashboard, câmbio e carteira de criptoativos. | V0.1 e controle de moeda, quantidade e cotações. |
| V0.3 | Acompanhar compromissos, recorrências, faturas e baixas. Preparar a infraestrutura compartilhada de IA. | V0.2, idempotência e agendamento. |
| V0.4 | Importar, classificar e conciliar sem duplicar lançamentos. | V0.3, ingestão documental segura, governança e alternativa manual. |
| V0.5 | Revisar comprovantes e consultar documentos com indicação de origem. | V0.4, perfis documentais e avaliação da recuperação. |
| V0.6 | Planejar orçamento, metas e projetos e comparar simulações. | Saldos e compromissos da V0.2 e V0.3. |
| V0.7 | Configurar o espaço com assistência, propor operações e controlar memórias. | Ferramentas autorizadas, documentos e planejamento. |
| V0.8 | Consultar tendências, saúde financeira e alertas. | Histórico autorizado, indicadores e preferências de entrega. |
| V0.9 | Demonstrar operação integrada, restauração, segurança e desempenho. | Fluxos anteriores e ambiente de ensaio autorizado. |
| V1.0 | Consolidar os fluxos aceitos e decidir sobre publicação. | Evidências de aceite, custos, riscos e autorização de publicação. |

A distribuição dos controles administrativos acompanha cada recurso. A V0.9 reforça verificações iniciadas na V0.1. Permanecem adiadas as FEATURES 10, 11 e 25 e o [MFA](../adr/ADR-192.md). Manter as esteiras locais e o histórico privado conforme a [ARQ-12](../architecture/ARQ-12-review.md).

## Passagem à etapa 11

O [primeiro conjunto de operações](V01.md) detalha a V0.1. A [revisão de passagem à etapa 11](REVIEW.md) foi aprovada em 31/12/2026. Seguir a [retomada da V0.1](../development/INDEX.md). Submeter em conjunto alterações relevantes de escopo, autorização, integridade, disponibilidade e custos. O desenvolvimento e os testes da V0.1 estão autorizados localmente no próximo contexto. Publicação e contratação de serviços permanecem fora dessa autorização.
