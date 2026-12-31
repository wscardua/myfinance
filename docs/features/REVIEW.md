# Etapa 5 — Revisão do escopo funcional da V1.0

**Encerramento aprovado** · v1.3 · 30/12/2026 · [Estado do projeto](../PROJECT_STATUS.md)

As [17 questões registradas](PENDING.md) foram aprovadas. Esta revisão reúne as 29 funcionalidades selecionadas no [catálogo](INDEX.md) e preserva as decisões anteriores. Em 30/12/2026, o proprietário aprovou o encerramento da etapa 5 e autorizou a [etapa 6 em cinco blocos](../business-rules/INDEX.md). Os detalhes de cada ficha permanecem vigentes.

## Escopo por funcionalidade

| Funcionalidade | Entrega prevista na V1.0 |
|---|---|
| [FEATURE 01](FEATURE-01.md) | Dashboard personalizável com saldos, previsões e indicadores autorizados. |
| [FEATURE 02](FEATURE-02.md) | Contas, subcontas, reservas virtuais e instituições globais ou privadas. |
| [FEATURE 03](FEATURE-03.md) | Receitas e despesas com categoria e fornecedor opcionais, divisão de valores e histórico. |
| [FEATURE 04](FEATURE-04.md) | Transferências próprias com câmbio, encargos e [trânsito seletivo](../adr/ADR-039.md). |
| [FEATURE 05](FEATURE-05.md) | Categorias, subcategorias e classificação posterior individual ou em lote. |
| [FEATURE 06](FEATURE-06.md) | Fornecedores privados do espaço, nomes alternativos e mesclagem confirmada. |
| [FEATURE 07](FEATURE-07.md) | Recorrências com exceções e estimativas manuais ou históricas. |
| [FEATURE 08](FEATURE-08.md) | Compromissos, vencimentos, baixas parciais e valores em aberto. |
| [FEATURE 09](FEATURE-09.md) | Cartões, limites, faturas, parcelamentos e antecipações. |
| [FEATURE 12](FEATURE-12.md) | Orçamentos por competência com acúmulo positivo opcional por categoria. |
| [FEATURE 13](FEATURE-13.md) | Fluxo realizado e projeções por cenário, sem duplicar compromissos. |
| [FEATURE 14](FEATURE-14.md) | Metas, evolução das reservas e vínculo opcional a projetos. |
| [FEATURE 15](FEATURE-15.md) | Projetos, orçamento, cobertura financeira e replanejamento assistido. |
| [FEATURE 16](FEATURE-16.md) | Simulações independentes dos registros efetivos, incluindo antecipações. |
| [FEATURE 17](FEATURE-17.md) | Importação com prévia, tratamento de pendências e reversão seletiva. |
| [FEATURE 18](FEATURE-18.md) | Conciliação por alocação com revisão de ambiguidades e dependências. |
| [FEATURE 19](FEATURE-19.md) | Comprovantes com leitura por item, revisão e vínculo a movimentações. |
| [FEATURE 20](FEATURE-20.md) | Lançamentos por texto com seleção e confirmação das operações. |
| [FEATURE 21](FEATURE-21.md) | Sugestões por item, classificação e aprendizado autorizado. |
| [FEATURE 22](FEATURE-22.md) | Assistente, configuração guiada, ferramentas autorizadas e confirmação de mudanças financeiras. |
| [FEATURE 23](FEATURE-23.md) | Tendências pessoais e comparações com dados suficientes e autorizados. |
| [FEATURE 24](FEATURE-24.md) | Alertas, resumos opcionais, preços de criptoativos e prazos documentais. |
| [FEATURE 26](FEATURE-26.md) | Preferências, memória privada, revisão e suspensão do aprendizado. |
| [FEATURE 27](FEATURE-27.md) | Indicadores e índice informativo de 0 a 100 com critérios explicáveis. |
| [FEATURE 28](FEATURE-28.md) | Documentos por perfil, busca com fontes, OCR e sugestões de lembretes. |
| [FEATURE 29](FEATURE-29.md) | Multimoedas, cotações manuais e automáticas e preservação de liquidações. |
| [FEATURE 30](FEATURE-30.md) | Usuários, espaços, permissões por recurso, suporte e sugestões. |
| [FEATURE 31](FEATURE-31.md) | Administração, ferramentas restritas, governança de IA e atendimento direto pelo administrador geral. |
| [FEATURE 32](FEATURE-32.md) | Carteira sem custódia, movimentações manuais e preços de referência. |

## Limites e passagem para a etapa 6

Continuam adiadas [dívidas e financiamentos](FEATURE-10.md), [investimentos](FEATURE-11.md) e [relatórios inteligentes avançados](FEATURE-25.md). Preservar o [adiamento do MFA](../adr/ADR-192.md), o [atendimento sem revisor](../adr/ADR-345.md) e o [acesso exclusivo do administrador geral à análise de feedback](../adr/ADR-234.md).

A aprovação do escopo não fixa parâmetros ainda abertos. A etapa 6 deverá detalhar as regras e exceções por domínio, incluindo calendários de recorrência, critérios de comparação, limites de defasagem e fórmula, pesos e cobertura mínima do índice de saúde financeira. Em 30/12/2026, a [RN-03.01](../business-rules/03-inteligencia-artificial.md) definiu a agregação das notas, os pesos e a cobertura do índice. A RN-03.02 definiu as escalas individuais e a janela de cálculo. Os prazos apresentados nos exemplos de lembretes não constituem padrões obrigatórios.

As [15 lacunas técnicas](../architecture/GAPS.md) dependem de evidências próprias. As esteiras continuam locais. O desenvolvimento da aplicação aguarda a conclusão da especificação.
