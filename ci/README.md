# CI/CD do orgfin4u

Os workflows estão em [.github/workflows](../.github/workflows). A configuração local não provisiona recursos. A publicação exige preparação explícita do ambiente.

## Validação

- Executar `bash ci/validate.sh` na raiz com Bash e Python 3.11 ou superior. O script verifica os documentos, os vínculos do [harness](../docs/harness/GUIA.md) e seus testes isolados quando a documentação está presente e exercita a publicação com um simulador temporário. Executar também `actionlint .github/workflows/*.yml`.
- A [CI](../.github/workflows/ci.yml) roda em push, pull request e execução manual em runner hospedado, sem credenciais de produção. Quando houver backend, portal ou contratos, exigir `ci/application.mk` com testes reais. Usar dados sintéticos.
- O [teste de publicação](test-release.sh) cobre sucesso, reversão compatível, suspensão, erro de migração e divergência de hash. Não comprova restauração ou funcionamento na nuvem.

## Contrato da aplicação ainda pendente

Implementar `ci/application.mk` junto com a aplicação. Os alvos `test` e `test-migrations` devem preparar dependências e testar código, contratos e migrações em banco isolado. O alvo `package` produz `dist/release.tar` com servidor, portal e manifesto de versões. O alvo `smoke-package` testa esse pacote em ambiente isolado. Excluir credenciais, documentos, dados reais e configurações privadas. Tratar os artefatos e logs de um repositório público como públicos.

## Habilitação futura da produção

1. Proteger a branch main e o ambiente `production`, restringir à main e exigir aprovação do responsável. Manter `DEPLOY_ENABLED` desativado até testar as proteções e a recuperação. Limitar a confiança OIDC ao repositório e ambiente autorizados. Não adicionar chaves AWS permanentes.
2. Configurar no ambiente as variáveis `AWS_REGION`, `DEPLOY_ROLE_ARN`, `RELEASE_BUCKET`, `EC2_INSTANCE_ID` e `DEPLOY_DOCUMENT`. Restringir a função de publicação à escrita no prefixo de versões, à execução do documento autorizado na instância prevista e à consulta do resultado. A instância lê os pacotes pelo perfil próprio. Manter os pacotes separados dos documentos financeiros.
3. Preparar a EC2 com agente SSM, AWS CLI, Bash, flock e Python 3.11+. Instalar [release.sh](release.sh) em `/opt/orgfin4u/bin/release.sh`, gravar o nome do bucket em `/etc/orgfin4u/release-bucket` e cadastrar [o documento SSM](deploy-document.yml). Restringir a alteração desses arquivos e do documento a administradores de infraestrutura.
4. Implementar `/opt/orgfin4u/bin/application` com a aplicação. O comando `preflight PACOTE` verifica compatibilidade, espaço, backup e ausência de operação inconclusiva. `stage PACOTE` prepara a versão isolada e guarda a referência anterior. `migrate` executa as migrações testadas. `activate` atualiza os processos. `health` verifica servidor, portal, filas e operações essenciais. `rollback-compatible` só retorna sucesso com compatibilidade comprovada. `rollback` recupera a aplicação anterior. `suspend` bloqueia as operações afetadas. Todos devem falhar com código diferente de zero em caso de erro. Não restaurar o banco automaticamente.
5. Validar primeiro fora de produção, inclusive falhas, indisponibilidade do monitor e recuperação. Configurar alertas externos ao administrador. Depois habilitar `DEPLOY_ENABLED=true` no ambiente protegido.

## Operação

Disparar [Publicação](../.github/workflows/release.yml) manualmente na main com o SHA completo da revisão. Conferir o resultado do empacotamento antes de autorizar a implantação. O workflow promove o mesmo pacote por digest. Uma reversão mantém a execução marcada como falha para investigação. Se perder a resposta, conferir o estado do comando na instância e as migrações antes de repetir.

O uso de SSM evita acesso SSH do runner à instância e requer agente, permissões e manutenção do documento. Avaliar custos de execução, armazenamento, tráfego e retenção antes da ativação. A distribuição do desktop tem fluxo próprio.
