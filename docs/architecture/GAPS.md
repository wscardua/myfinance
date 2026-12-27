# Lacunas transversais

**15 abertas** · v1.36 · 27/12/2026 · [Índice](../INDEX.md)

Cada linha indica onde detalhar e verificar o requisito. A aprovação da diretriz não encerra a lacuna.

| ID | Tema | Etapa sugerida | Evidência proposta para fechamento |
|---|---|---|---|
| L01 | Funcionamento sem IA externa | ARQ-06 | Teste de funções determinísticas e [continuidade manual](../adr/ADR-069.md) com LLM indisponível |
| L02 | Governança dos recursos computacionais | [ARQ-09](ARQ-09-events.md) e ARQ-12 | Comparação do [consumo estimado e observado por etapa](../adr/ADR-158.md) e do [custo de coordenação dos lotes adaptativos](../adr/ADR-159.md) sob saturação com [capacidade compartilhada entre filas](../adr/ADR-157.md), [espera por classe e latência financeira](../adr/ADR-156.md), [consistência e custo dos indicadores por motivo](../adr/ADR-171.md), [calibração dos limites e janelas de alerta](../adr/ADR-172.md) e da [tolerância a atrasos na coleta](../adr/ADR-173.md), medição da [contenção no estado do disjuntor](../adr/ADR-151.md) e do [custo das renovações de reservas](../adr/ADR-152.md) |
| L03 | Permissões por recurso individual | [ARQ-10](ARQ-10-security.md) | Verificar [privacidade inicial no cadastro e na importação](../adr/ADR-175.md) e [seleção e revogação por recurso](../adr/ADR-174.md) também em buscas, indicadores, respostas da IA e tarefas enfileiradas. Conferir [limites e revogação da delegação](../adr/ADR-176.md) e [ausência de reativação automática após perda de permissão](../adr/ADR-177.md). Verificar [aceitação e revalidação do titular em rotinas automáticas](../adr/ADR-178.md) e [renovação da aceitação por mudança de escopo](../adr/ADR-179.md). Conferir o [isolamento da versão em execução durante a espera](../adr/ADR-180.md) e a [concorrência entre substituição e aceite](../adr/ADR-181.md). Validar a [nova seleção após retorno por convite](../adr/ADR-182.md) e a [revalidação após suspensão temporária](../adr/ADR-183.md). Conferir o [aceite da transferência de projeto e a preservação das permissões dos recursos vinculados](../adr/ADR-184.md) e os [limites de consulta durante a pendência de titularidade](../adr/ADR-185.md). Testar a [separação entre solicitante e aprovador na regularização](../adr/ADR-186.md) e a [validade da indicação prévia de sucessor](../adr/ADR-187.md). Validar a [revogação da edição antes do salvamento e a separação entre previsto e realizado](../adr/ADR-188.md) |
| L04 | Versionamento de configurações críticas | ARQ-06 e ARQ-08 | Rastreio de execução até as versões usadas, incluindo [mudança e reversão da estratégia de busca](../adr/ADR-143.md) com índice compatível |
| L05 | Proteção contra instruções maliciosas contidas nos documentos processados pela IA | ARQ-08 e [ARQ-10](ARQ-10-security.md) | Testar os [guardrails](../adr/ADR-089.md) em [pares sintéticos com e sem instruções indevidas](../adr/ADR-142.md), verificando separadamente segurança e qualidade do resumo autorizado |
| L06 | Políticas de privacidade por funcionalidade de IA | ARQ-06 e [ARQ-10](ARQ-10-security.md) | Detalhar a [matriz aprovada](../adr/ADR-067.md) por recurso, tarefa, ferramenta e provedor e verificar os envios e [controles](../adr/ADR-089.md) inclusive em rotas alternativas |
| L07 | Fusos horários e localização | ARQ-05 | Verificar no produto os [casos do ADR-048](../adr/ADR-048.md) de virada de mês, mudança de fuso e horário de verão |
| L08 | Internacionalização | ARQ-11 | Formatação por região e idioma |
| L09 | Exportação e portabilidade dos dados dos usuários | [ARQ-10](ARQ-10-security.md) | Exportação validada por workspace |
| L10 | Distribuição e atualização do aplicativo Electron | ARQ-11 e ARQ-12 | Atualização e recuperação do cliente |
| L11 | Controle de versão dos modelos de IA | ARQ-06 | Inventário de revisões por execução e verificação das [exceções por tarefa](../adr/ADR-071.md) e da [vigência](../adr/ADR-072.md) em cada tentativa |
| L12 | Indisponibilidade de dependências externas | [ARQ-09](ARQ-09-events.md) e ARQ-12 | Cenários de falha e recuperação por integração, incluindo [resultados incertos e prevenção de reenvios indevidos](../adr/ADR-149.md) e [pausa seletiva e retomada gradual](../adr/ADR-150.md), com [reinícios e respostas tardias](../adr/ADR-151.md) |
| L13 | Testes de carga | ARQ-12 | Medições com cargas mistas |
| L14 | Exclusão e desativação coordenada de workspaces | [ARQ-10](ARQ-10-security.md) | Verificação de arquivos, índices e memórias derivados |
| L15 | Orçamento operacional de infraestrutura e IA | ARQ-12 | Estimativa por volume e limites de consumo |
