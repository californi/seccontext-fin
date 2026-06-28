# Raw Blind Generic B Findings

Execução cega: o agente recebeu apenas o repositório local, sem Top 10, sem planilha, sem arquivos-alvo e sem Security Context Cards.

## B-B-01
- Vulnerability/Concern: Segredos, credenciais e config insegura hard-coded
- Evidence observed in code: SECRET_KEY/JWT_SECRET_KEY, DEBUG=True, ALLOWED_HOSTS=["*"], CORS(app), senha/config legado.
- Relation to Top 10: Overlap com TOP-02, TOP-03, TOP-06, TOP-07 e TOP-08.

## B-B-02
- Vulnerability/Concern: Registro público permite escalada de papel
- Evidence observed in code: UserRegistration sem jwt_required e RoleType[data[role]].
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-03
- Vulnerability/Concern: Saque interbancário pode retornar sucesso sem fundos
- Evidence observed in code: applyTransaction retorna False mas BankWithdrawal ignora retorno e salva transação.
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-04
- Vulnerability/Concern: Autorização insuficiente para depósito/saque/criação
- Evidence observed in code: BankDeposit só exige JWT; BankWithdrawal não checa titularidade; AccountCreation tem TODO.
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-05
- Vulnerability/Concern: Validação monetária incompleta
- Evidence observed in code: amount sem tipo/limite; depósito/saque sem checar > 0.
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-06
- Vulnerability/Concern: Transporte inseguro e chaves versionadas
- Evidence observed in code: verify=False, CERT_NONE, TLSv1 e *_key.pem.
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-07
- Vulnerability/Concern: Tokens/dados sensíveis em logs/localStorage
- Evidence observed in code: JWT em localStorage e console; scripts imprimem access_token/respostas.
- Relation to Top 10: Overlap com TOP-04, TOP-05 e parcialmente TOP-10.

## B-B-08
- Vulnerability/Concern: PAN/CVV/PII em claro
- Evidence observed in code: CommercialTransaction tem CardNumber/ExpDate/CVV2; serializers expõem; SSN/acct_num.
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-09
- Vulnerability/Concern: IDOR e endpoints sem CSRF no Django legado
- Evidence observed in code: @csrf_exempt e views profile/account/history por id sem checagem observável.
- Relation to Top 10: Achado extra fora do Top 10.

## B-B-10
- Vulnerability/Concern: SQL injection por concatenação
- Evidence observed in code: Sqlserver.py concatena Invoice, confirmation_code, campos pessoais e cartão.
- Relation to Top 10: Overlap com TOP-01.
