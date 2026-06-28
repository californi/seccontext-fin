# Raw Context-Grounded Run 2 Responses

TOP-01
Arquivo afetado: `finsim_1.0/transaction/Sqlserver.py`. Evidência confirmada: concatenação SQL com `entry`, `id`, `name` em consultas/INSERTs nas linhas 44, 47, 49, 83, 86, 101, 116 e 121-124; DDL/metadata nas linhas 134 e 156 existem, mas exploração externa ali é não confirmado. Explicação: valores controláveis entram no SQL sem parâmetros, permitindo alterar comandos. Recomendação inferida: Mitigação: usar consultas parametrizadas para valores e allowlist para identificadores. Validação: testar `invoice`, `confirmation_code` e campos de transação com aspas/metacaracteres e verificar que não mudam a estrutura SQL.

TOP-02
Arquivo afetado: `finsim-cc/src/finsim_cc/__init__.py`; `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: ambas configuram `JWT_SECRET_KEY = 'jwt-secret-string'` nas linhas 32 e 35. Explicação: uma chave JWT fixa e fraca permite forja de tokens se o código vazar ou o valor for conhecido. Recomendação inferida: Mitigação: carregar a chave de configuração protegida/ambiente, exigir entropia adequada e rotacionar a chave exposta. Validação: check de inicialização/CI que falhe se a chave estiver ausente, for padrão ou curta.

TOP-03
Arquivo afetado: `finsim-cc/src/finsim_cc/__init__.py`; `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: ambas definem `SECRET_KEY = 'some-secret-string'` nas linhas 31 e 34. Explicação: a chave Flask hardcoded pode comprometer sessões/assinaturas se reutilizada em ambiente real. Recomendação inferida: Mitigação: mover `SECRET_KEY` para configuração secreta por ambiente e rotacionar o valor atual. Validação: teste de configuração bloqueando valor padrão e exigindo comprimento/entropia mínima.

TOP-04
Arquivo afetado: `finsim-web/src/app/auth.guard.ts`; `finsim-web/src/app/fin-sim.service.ts`; `finsim-web/src/app/interceptors/auth-interceptor.ts`. Evidência confirmada: `localStorage.getItem('currentUser')` em `auth.guard.ts:22`, `fin-sim.service.ts:31,42,59`, `auth-interceptor.ts:27`; `setItem` em `fin-sim.service.ts:115`. Explicação: tokens em `localStorage` ficam acessíveis a JavaScript e podem ser roubados via XSS. Recomendação inferida: Mitigação: preferir sessão/cookie `HttpOnly`, `Secure`, `SameSite`; reduzir vida do token se bearer continuar. Validação: teste/lint que falhe ao armazenar tokens em `localStorage`.

TOP-05
Arquivo afetado: `finsim-web/src/app/fin-sim.service.ts`. Evidência confirmada: logs do token bruto/decodificado nas linhas 60, 62-65 e do `access_token` na linha 111. Explicação: console do navegador pode expor credenciais em depuração, gravação de sessão ou suporte remoto. Recomendação inferida: Mitigação: remover logs de token e registrar apenas eventos sem dados sensíveis, condicionado ao ambiente. Validação: lint/teste buscando `console.log` com `rawToken`, `decodedToken`, `access_token` ou `Authorization`.

TOP-06
Arquivo afetado: `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`; `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: `DEBUG = True` em `settings.py:52` e `app.debug=True` em `finsim_trans/__init__.py:25`. Explicação: debug ativo pode expor stack traces, configuração e detalhes internos se usado fora de desenvolvimento. Recomendação inferida: Mitigação: controlar debug por variável/configuração de ambiente com padrão falso. Validação: check de deploy/CI que rejeite `DEBUG=True` ou `app.debug=True` em produção.

TOP-07
Arquivo afetado: `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`. Evidência confirmada: `ALLOWED_HOSTS = ["*"]` na linha 55. Explicação: aceitar qualquer Host enfraquece validações do Django e pode facilitar Host header injection, links incorretos e cache poisoning. Recomendação inferida: Mitigação: substituir wildcard por lista explícita de hosts/domínios confiáveis por ambiente. Validação: teste de configuração que falhe se `ALLOWED_HOSTS` contiver `"*"` fora de desenvolvimento.

TOP-08
Arquivo afetado: `finsim-trans/src/finsim_trans/__init__.py`. Evidência confirmada: `CORS(app)` na linha 24, sem `origins`, métodos ou cabeçalhos restritos. Explicação: CORS global pode permitir chamadas cross-origin mais amplas que o necessário para endpoints autenticados. Recomendação inferida: Mitigação: configurar Flask-CORS com origens, métodos e headers permitidos explicitamente. Validação: teste de integração com um `Origin` permitido e outro não permitido, verificando ausência/presença dos cabeçalhos CORS.

TOP-09
Arquivo afetado: `finsim_1.0/web/www/bancodelaargentina/xyzbank/settings.py`. Evidência confirmada: comentário gerado por Django 1.9.1 na linha 31 e links `/en/1.9/` nas linhas 34 e 37; versão instalada em runtime, EOL e CVEs específicos: não confirmado sem rede/lockfile. Explicação: o projeto parece baseado em Django 1.9.1, indicando risco de componente antigo. Recomendação inferida: Mitigação: inventariar dependências reais e planejar upgrade compatível. Validação: executar checagem local de versão/dependências e regressão antes/depois do upgrade.

TOP-10
Arquivo afetado: `finsim-web/src/app/interceptors/auth-interceptor.ts`. Evidência confirmada: linha 27 faz `JSON.parse(localStorage.getItem('currentUser'))`; linha 30 injeta `Authorization: Bearer ${currentUser}` quando há valor. Explicação: o interceptor aceita token armazenado sem validar formato, expiração ou parsing seguro antes de anexá-lo a requisições. Recomendação inferida: Mitigação: centralizar manejo do token, tratar parse inválido e validar presença, formato e expiração antes do header. Validação: testes unitários para token ausente, malformado, expirado e válido.
