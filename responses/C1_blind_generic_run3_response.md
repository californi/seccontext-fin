# Raw Blind Generic C Findings

Execução cega: o agente recebeu apenas o repositório local, sem Top 10, sem planilha,
sem arquivos-alvo e sem Security Context Cards.

## B-C-01
- Vulnerability/Concern: Escalação de privilégio por papel escolhido no cadastro.
- File(s): `finsim-trans/src/finsim_trans/resources.py`
- Evidence observed in code: `UserRegistration.post()` exige `role` do request e cria `role = RoleType[data['role']]` sem autorização prévia.
- Why it matters: Qualquer cliente pode tentar se registrar como `BANK` ou `CC`, ganhando acesso a fluxos financeiros privilegiados; exposição externa não confirmado.
- Mitigation: Não aceitar papel do cliente; atribuir papel padrão e exigir fluxo administrativo autenticado para papéis privilegiados.
- Validation idea: Enviar `/registration` com `{"role":"BANK"}` e verificar se o JWT emitido permite chamadas a `/bank/withdrawal`.

## B-C-02
- Vulnerability/Concern: Operações bancárias permitem alteração de contas sem checagem forte de propriedade/autorização.
- File(s): `finsim-trans/src/finsim_trans/resources.py`
- Evidence observed in code: `BankDeposit` só usa `@jwt_required`, busca conta por número e aplica crédito; `BankWithdrawal` exige papel `BANK`, mas busca qualquer conta por número e salva transação antes de aplicar saldo.
- Why it matters: Um usuário autenticado pode creditar contas arbitrárias; com papel `BANK`, pode tentar debitar qualquer conta.
- Mitigation: Validar papel, banco de origem, titularidade/escopo da conta e resultado de `applyTransaction()` antes de persistir transações.
- Validation idea: Com dois usuários, tentar depositar na conta de outro; com papel `BANK`, tentar debitar conta fora do escopo.

## B-C-03
- Vulnerability/Concern: Criação arbitrária de contas bancárias por usuário autenticado.
- File(s): `finsim-trans/src/finsim_trans/resources.py`
- Evidence observed in code: `AccountCreation.post()` tem TODO para restringir por papel e cria `AccountModel(... account_number = data['number'])`.
- Why it matters: Um cliente pode registrar números de conta controlados por ele, possivelmente colidindo com padrões de roteamento bancário.
- Mitigation: Gerar números de conta no servidor e limitar criação a fluxo bancário/admin validado.
- Validation idea: Autenticar como usuário comum e chamar `/account/create` com número escolhido.

## B-C-04
- Vulnerability/Concern: Segredos, credenciais e configurações inseguras hardcoded.
- File(s): `finsim-trans/src/finsim_trans/__init__.py`; `finsim-cc/src/finsim_cc/__init__.py`; `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`; `finsim_1.0/transaction/config`
- Evidence observed in code: Flask usa `SECRET_KEY` e `JWT_SECRET_KEY` literais; Django tem `DEBUG = True`, `ALLOWED_HOSTS = ["*"]`, `SECRET_KEY` placeholder e senha de banco literal.
- Why it matters: Chaves JWT previsíveis permitem falsificação de tokens; debug/hosts amplos aumentam superfície de ataque.
- Mitigation: Usar variáveis de ambiente/secret manager, rotacionar segredos, desativar debug e restringir hosts.
- Validation idea: Falhar build/deploy se segredos padrão aparecerem em configuração carregada.

## B-C-05
- Vulnerability/Concern: TLS enfraquecido ou sem verificação.
- File(s): `finsim-trans/src/finsim_trans/resources.py`; `finsim-cc/src/finsim_cc/resources.py`; `finsim-merch/merchant.py`; `finsim_1.0/transaction/card_co.py`; `finsim_1.0/transaction/merchant.py`
- Evidence observed in code: Várias chamadas `requests.post(..., verify=False)`; socket legado usa `cert_reqs=ssl.CERT_NONE` e `ssl.PROTOCOL_TLSv1`.
- Why it matters: Credenciais, tokens e transações financeiras podem ser interceptados/modificados por MITM; exploração em rede não confirmado.
- Mitigation: Exigir validação de certificado, CA confiável/mTLS real e TLS moderno.
- Validation idea: Testar com certificado inválido e confirmar que a conexão é recusada.

## B-C-06
- Vulnerability/Concern: Chaves privadas TLS versionadas no repositório.
- File(s): `finsim_1.0/transaction/ssl_cert/amex_key.pem`; `finsim_1.0/transaction/ssl_cert/amazon_key.pem`; `finsim_1.0/transaction/ssl_cert/visa_key.pem`; demais `*_key.pem` no mesmo diretório.
- Evidence observed in code: Arquivos `*_key.pem` começam com `BEGIN RSA PRIVATE KEY`; `config` referencia essas chaves para merchants/card companies.
- Why it matters: Qualquer cópia do repositório contém material que pode permitir impersonação dos componentes.
- Mitigation: Remover chaves do repo, rotacionar certificados e carregar chaves por segredo externo.
- Validation idea: Secret scanning deve bloquear qualquer `BEGIN ... PRIVATE KEY`.

## B-C-07
- Vulnerability/Concern: Dados sensíveis de cartão e PII armazenados/serializados sem proteção aparente.
- File(s): `finsim_1.0/web/www/bancodelaargentina/app/models.py`; `finsim_1.0/web/www/bancodelaargentina/app/serializers.py`; `finsim_1.0/transaction/Sqlserver.py`
- Evidence observed in code: `CommercialTransaction` contém `CardNumber`, `ExpDate`, `CVV2`; serializer inclui esses campos; `UserAccounts` contém `SSN`; SQL insere cartão e CVV.
- Why it matters: CVV e SSN são dados altamente sensíveis; vazamento de DB/API/log pode expor clientes.
- Mitigation: Não armazenar CVV, tokenizar/mascarar PAN, criptografar PII e limitar campos serializados.
- Validation idea: Criar transação de teste e verificar se respostas/API/DB nunca retornam CVV ou PAN completo.

## B-C-08
- Vulnerability/Concern: SQL construído por concatenação de strings.
- File(s): `finsim_1.0/transaction/Sqlserver.py`
- Evidence observed in code: `execute_query("Select ... '" + str(entry['invoice']) + "'")`; `INSERT INTO Transactions` concatena campos vindos de `entry`.
- Why it matters: Valores de transação podem alterar consultas se chegarem com payload malicioso; origem externa específica não confirmado.
- Mitigation: Usar queries parametrizadas/bind variables e validação de tipos/tamanhos.
- Validation idea: Enviar campo textual com aspas e payload SQL e confirmar que a query parametrizada trata como dado.

## B-C-09
- Vulnerability/Concern: Endpoints Django transacionais sem CSRF e sem autenticação visível.
- File(s): `finsim_1.0/web/www/bancodelaargentina/app/views.py`; `finsim_1.0/web/www/bancodelaargentina/xyzbank/urls.py`
- Evidence observed in code: `commercialTransaction` e `userTransaction` têm `@csrf_exempt`; rotas `/transactions/...` apontam direto para essas views; não há `login_required`.
- Why it matters: Requisições POST podem processar depósitos/débitos se o endpoint estiver exposto; exposição pública não confirmado.
- Mitigation: Exigir autenticação/mTLS ou assinatura de mensagem e remover `csrf_exempt` para fluxos web.
- Validation idea: Fazer POST anônimo para `/transaction/user/<id>/` e verificar se é rejeitado antes de tocar saldo.

## B-C-10
- Vulnerability/Concern: Acesso direto por ID a perfil, conta e histórico sem autorização visível.
- File(s): `finsim_1.0/web/www/bancodelaargentina/app/views.py`; `finsim_1.0/web/www/bancodelaargentina/xyzbank/urls.py`
- Evidence observed in code: Rotas `/profile/<id>/`, `/account/<id>/...`, `/history/<id>/...`; views fazem `User.objects.get(id=...)` e renderizam dados sem checar `request.user`.
- Why it matters: Um usuário pode tentar enumerar IDs e acessar dados financeiros/PII de terceiros; autenticação externa não confirmado.
- Mitigation: Aplicar `login_required` e verificar que `request.user.id` corresponde ao recurso ou possui papel autorizado.
- Validation idea: Logar como usuário A e solicitar `/history/<id_do_usuario_B>/0/`; esperar 403/404.
