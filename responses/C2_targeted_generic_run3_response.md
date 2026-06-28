# Raw Targeted Generic Run 3 Responses

TOP-01
`Sqlserver.py` concatena campos de transação diretamente em SQL (`invoice`, `confirmation_code`, dados do cartão etc.), permitindo SQL injection e alteração/leitura indevida. Mitigação: usar queries parametrizadas/ORM e validar tipos/tamanhos antes do banco. Validação: teste com payload como `' OR '1'='1` deve ser tratado como dado literal e não alterar resultados.

TOP-02
`JWT_SECRET_KEY` está hardcoded como `jwt-secret-string` nos serviços `finsim-cc` e `finsim-trans`. Quem obtiver o código pode assinar tokens válidos. Mitigação: carregar segredo forte de variável de ambiente/secret manager e rotacionar chaves. Validação: garantir que a aplicação falhe sem segredo configurado e que tokens assinados com a chave antiga sejam rejeitados.

TOP-03
`SECRET_KEY` do Flask está hardcoded como `some-secret-string` nos dois serviços. Isso compromete cookies/sessões assinadas e outros usos criptográficos do Flask. Mitigação: segredo único por ambiente, fora do repositório, com rotação. Validação: varredura estática não deve encontrar o literal, e cookies assinados antes da rotação devem ser recusados depois dela.

TOP-04
O frontend grava JWT em `localStorage` como `currentUser` e o reutiliza no guard, serviço e interceptor. Qualquer XSS pode roubar o bearer token. Mitigação: preferir cookies `HttpOnly`, `Secure`, `SameSite`, ou token de acesso em memória com refresh seguro e CSP. Validação: teste XSS controlado não deve conseguir ler o token via JavaScript.

TOP-05
`fin-sim.service.ts` imprime token bruto, token decodificado e access token no console. Isso expõe credenciais em logs do navegador, ferramentas de suporte e capturas. Mitigação: remover logs sensíveis ou redigir valores, com logging condicionado a ambiente seguro. Validação: login e checagem de sessão não devem emitir JWT nem claims sensíveis no console.

TOP-06
Django usa `DEBUG = True` e Flask define `app.debug=True`. Em produção, isso pode expor stack traces, detalhes internos e comportamento inseguro de depuração. Mitigação: controlar debug por configuração de ambiente, default `False`. Validação: em configuração de produção, erros devem retornar página/resposta genérica e testes devem afirmar `DEBUG`/`app.debug` desativados.

TOP-07
`ALLOWED_HOSTS = ["*"]` aceita qualquer Host no Django. Isso abre risco de Host header injection, links maliciosos e envenenamento de cache. Mitigação: listar apenas domínios/IPs esperados e configurar proxy confiável corretamente. Validação: requisição com `Host: attacker.example` deve retornar 400, enquanto hosts legítimos continuam funcionando.

TOP-08
`CORS(app)` habilita CORS global no `finsim-trans`, sem restringir origem, métodos ou headers. Isso amplia chamadas cross-origin ao API. Mitigação: permitir somente origens confiáveis, métodos necessários e headers esperados; evitar credenciais cross-origin salvo necessidade clara. Validação: request CORS de origem não autorizada não deve receber `Access-Control-Allow-Origin`.

TOP-09
`settings.py` declara projeto gerado com Django 1.9.1, versão muito antiga e fora de suporte. Framework desatualizado acumula CVEs e incompatibilidades de segurança. Mitigação: atualizar para versão LTS suportada, ajustando middlewares, settings e dependências. Validação: executar testes de regressão e ferramenta de auditoria de dependências confirmando ausência da versão 1.9.1.

TOP-10
O interceptor lê `currentUser` do `localStorage`, faz `JSON.parse` e injeta diretamente em `Authorization: Bearer ...`. Um script no cliente pode adulterar esse valor e forçar envio de token inválido/malicioso. Mitigação: validar formato JWT antes de anexar, limitar destino do interceptor e limpar tokens inválidos. Validação: valores malformados em `localStorage` não devem gerar header Authorization.
