# Raw Context-Grounded Run 3 Responses

TOP-01
Arquivo afetado: `finsim_1.0/transaction/Sqlserver.py`. Evidência confirmada: consultas e INSERTs concatenam `entry`, `id`, `name` e nomes de tabela, ex. linhas 44, 83, 101, 121-124, 134, 156. Explicação: entrada externa pode alterar SQL. Recomendação inferida: usar parâmetros/prepared statements para valores e allowlist para tabelas. Validação: testar payloads SQL em `invoice`, `confirmation_code` e campos de transação.

TOP-02
Arquivo afetado: `finsim-cc/src/finsim_cc/__init__.py`; `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: `JWT_SECRET_KEY = 'jwt-secret-string'` nas linhas 32 e 35. Explicação: segredo fixo permite forjar JWT se conhecido. Recomendação inferida: carregar segredo forte via ambiente/secret manager e rotacionar. Validação: teste de startup/CI bloqueando valor padrão ou ausente.

TOP-03
Arquivo afetado: `finsim-cc/src/finsim_cc/__init__.py`; `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: `SECRET_KEY = 'some-secret-string'` nas linhas 31 e 34. Explicação: chave Flask previsível compromete sessões e tokens assinados. Recomendação inferida: usar segredo forte fora do código e rotação. Validação: checagem de configuração rejeitando chave padrão/fraca.

TOP-04
Arquivo afetado: `finsim-web/src/app/auth.guard.ts`, `fin-sim.service.ts`, `interceptors/auth-interceptor.ts`. Evidência confirmada: `localStorage.getItem('currentUser')` e `setItem` nas linhas 22, 31, 42, 59, 115 e 27. Explicação: XSS consegue ler o JWT. Recomendação inferida: preferir cookie `HttpOnly/Secure/SameSite` ou reduzir exposição/vida útil. Validação: teste estático que proíba token de sessão em `localStorage`.

TOP-05
Arquivo afetado: `finsim-web/src/app/fin-sim.service.ts`. Evidência confirmada: logs de `rawToken`, `decodedToken` e `accessToken.access_token` nas linhas 60, 62-65 e 111. Explicação: tokens aparecem no console e podem vazar em suporte/telemetria. Recomendação inferida: remover logs sensíveis e condicionar logs não sensíveis por ambiente. Validação: lint/teste bloqueando `console.log` com tokens ou `Authorization`.

TOP-06
Arquivo afetado: `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`; `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: `DEBUG = True` linha 52 e `app.debug=True` linha 25. Explicação: debug em produção pode expor stack traces e dados internos. Recomendação inferida: controlar por ambiente, padrão falso em produção. Validação: check de deploy falhando para debug ativo.

TOP-07
Arquivo afetado: `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`. Evidência confirmada: `ALLOWED_HOSTS = ["*"]` linha 55. Explicação: aceita qualquer Host, ampliando risco de host-header injection e cache poisoning. Recomendação inferida: listar apenas domínios/hosts confiáveis por ambiente. Validação: teste de configuração rejeitando `"*"` em produção.

TOP-08
Arquivo afetado: `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: `CORS(app)` linha 24, sem restrições visíveis. Explicação: CORS global pode permitir origens indevidas acessando respostas da API. Recomendação inferida: configurar `origins`, métodos e cabeçalhos explicitamente permitidos. Validação: teste com Origin permitido e não permitido verificando cabeçalhos CORS.

TOP-09
Arquivo afetado: `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`. Evidência confirmada: parcialmente confirmada; linha 31 diz gerado por Django 1.9.1 e links 1.9. Runtime instalado, EOL/CVEs específicos: não confirmado localmente. Explicação: versão indicada é antiga. Recomendação inferida: inventariar dependências e planejar upgrade de Django com regressão. Validação: lockfile/checagem de versão e testes antes/depois.

TOP-10
Arquivo afetado: `finsim-web/src/app/interceptors/auth-interceptor.ts`. Evidência confirmada: linha 27 faz `JSON.parse(localStorage.getItem('currentUser'))`; linha 30 injeta `Authorization: Bearer ${currentUser}` se houver valor. Explicação: token manipulado no cliente é anexado sem validação de formato/expiração. Recomendação inferida: validar parse, presença, formato JWT e expiração antes do header. Validação: testes para token ausente, malformado, expirado e válido.
