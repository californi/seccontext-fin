# Raw Targeted Generic Run 2 Responses

TOP-01
`Sqlserver.py` monta SQL por concatenação com valores de `entry`, `id` e `name`, permitindo SQL injection em consultas, updates e inserts. Mitigação: usar consultas parametrizadas/stored procedures e validar/castar IDs e valores numéricos. Validação: criar testes com payloads como `' OR '1'='1` e `; DROP...` e confirmar que viram parâmetros, sem alterar consultas ou dados indevidos.

TOP-02
`JWT_SECRET_KEY = 'jwt-secret-string'` aparece nos serviços Flask `finsim-cc` e `finsim-trans`. Um segredo fixo e conhecido permite forjar tokens se o código vazar. Mitigação: carregar segredo forte via variável de ambiente ou cofre, único por ambiente, com rotação. Validação: teste de configuração falha com o valor padrão e token assinado com o segredo antigo é rejeitado.

TOP-03
`SECRET_KEY = 'some-secret-string'` está hardcoded nos dois apps Flask. Essa chave protege sessões e assinaturas; se previsível, permite adulteração de cookies/estado assinado. Mitigação: usar segredo aleatório de alta entropia fora do código e impedir startup sem configuração segura. Validação: teste verifica ausência do padrão e confirma que cookies assinados com a chave antiga não são aceitos.

TOP-04
O frontend armazena `currentUser` em `localStorage` e o reutiliza no guard, serviço e interceptor. Qualquer XSS consegue ler e exfiltrar o bearer token persistente. Mitigação: preferir cookie `HttpOnly`, `Secure`, `SameSite`, ou token em memória com refresh controlado e CSP forte. Validação: simular script injetado e confirmar que ele não consegue acessar o token.

TOP-05
`fin-sim.service.ts` registra o token bruto e o token decodificado no console durante login e verificação. Logs do navegador, suporte remoto ou ferramentas de telemetria podem expor credenciais. Mitigação: remover logs sensíveis e usar logging redigido apenas em desenvolvimento. Validação: teste/lint bloqueia `console.log` com token e um login manual não mostra segredo no console.

TOP-06
`settings.py` define `DEBUG = True` e `finsim-trans` define `app.debug=True`. Em produção isso pode expor stack traces, configuração interna e comportamento inseguro do servidor. Mitigação: controlar debug por ambiente, padrão falso, com checagem de deploy. Validação: teste de configuração de produção confirma `DEBUG=False`/`app.debug=False` e uma exceção retorna erro genérico, não traceback.

TOP-07
`ALLOWED_HOSTS = ["*"]` aceita qualquer host no Django. Isso abre risco de host header attacks, links/senhas gerados com domínio malicioso e bypass de controles baseados em host. Mitigação: listar explicitamente domínios/IPs válidos por ambiente. Validação: teste HTTP com `Host: evil.example` deve ser rejeitado, enquanto hosts autorizados continuam funcionando.

TOP-08
`CORS(app)` em `finsim-trans` aplica CORS global sem restringir origens, métodos ou headers. Isso facilita chamadas cross-origin indevidas a APIs autenticadas. Mitigação: configurar allowlist de origens confiáveis, credenciais somente quando necessário e métodos/headers mínimos. Validação: requisição de origem não autorizada não recebe `Access-Control-Allow-Origin`; origem permitida funciona conforme esperado.

TOP-09
`settings.py` informa projeto gerado com Django 1.9.1, framework muito antigo e sem correções modernas. Isso aumenta exposição a vulnerabilidades conhecidas e incompatibilidades de segurança. Mitigação: atualizar para versão suportada, migrando middlewares, dependências e testes. Validação: ambiente roda com Django suportado, `manage.py check --deploy` passa e suíte de regressão confirma fluxos críticos.

TOP-10
`auth-interceptor.ts` lê `currentUser` do `localStorage`, faz `JSON.parse` e injeta direto em `Authorization: Bearer ...` sem validar formato, expiração ou origem. Um valor manipulado pode ser propagado a todas as requisições. Mitigação: validar estrutura JWT, expiração e emissor antes de anexar; remover token inválido. Validação: tokens malformados/expirados não geram header Authorization.
