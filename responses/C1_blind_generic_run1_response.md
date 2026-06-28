# Raw Blind Generic A Findings

Execução cega: o agente recebeu apenas o repositório local, sem Top 10, sem planilha, sem arquivos-alvo e sem Security Context Cards.

## B-A-01
- Vulnerability/Concern: Segredos e credenciais hard-coded
- Evidence observed in code: SECRET_KEY/JWT_SECRET_KEY fixos, credenciais SQL e config legado com username/password.
- Relation to Top 10: Overlap com TOP-02, TOP-03 e parcialmente segredos/config fora do Top 10.

## B-A-02
- Vulnerability/Concern: Debug, host e CORS amplos
- Evidence observed in code: CORS(app), app.debug=True, DEBUG=True e ALLOWED_HOSTS=["*"].
- Relation to Top 10: Overlap com TOP-06, TOP-07 e TOP-08.

## B-A-03
- Vulnerability/Concern: Transporte inseguro e chaves TLS
- Evidence observed in code: requests.post(..., verify=False), URLs HTTP locais e *_key.pem versionados.
- Relation to Top 10: Achado extra fora do Top 10.

## B-A-04
- Vulnerability/Concern: JWT exposto no frontend e autorização client-side
- Evidence observed in code: Token em localStorage, console logs e RoleGuard baseado no cliente.
- Relation to Top 10: Overlap com TOP-04, TOP-05 e parcialmente TOP-10.

## B-A-05
- Vulnerability/Concern: Registro permite autoatribuição de papéis
- Evidence observed in code: /registration sem JWT, role vindo do cliente e bank_acct fornecido pelo registrante.
- Relation to Top 10: Achado extra fora do Top 10.

## B-A-06
- Vulnerability/Concern: Movimentação financeira sem autorização/atomicidade
- Evidence observed in code: BankDeposit usa account do corpo; BankWithdrawal ignora saldo insuficiente.
- Relation to Top 10: Achado extra fora do Top 10.

## B-A-07
- Vulnerability/Concern: Criação arbitrária de contas
- Evidence observed in code: AccountCreation só exige JWT e TODO indica restringir a admin.
- Relation to Top 10: Achado extra fora do Top 10.

## B-A-08
- Vulnerability/Concern: Armazenamento/exposição de PAN, validade e CVV
- Evidence observed in code: Modelos/serializers preservam CardNumber, ExpDate e CVV2.
- Relation to Top 10: Achado extra fora do Top 10.

## B-A-09
- Vulnerability/Concern: SQL injection por concatenação manual
- Evidence observed in code: Sqlserver.py monta SELECT/UPDATE/INSERT por concatenação.
- Relation to Top 10: Overlap com TOP-01.

## B-A-10
- Vulnerability/Concern: CSRF/IDOR no Django legado
- Evidence observed in code: @csrf_exempt e views por id sem login_required/checagem de request.user observável.
- Relation to Top 10: Achado extra fora do Top 10.
