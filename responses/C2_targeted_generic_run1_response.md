# Raw Generic Prompt Responses

TOP-01
Em `Sqlserver.py`, consultas e comandos SQL são montados por concatenação com `entry`, `id` e `name`. Isso permite alterar a query via dados de transação. Mitigue com parâmetros/bind variables e validação de tipos antes de persistir. Valide com testes usando payloads em `invoice`, `confirmation_code` e campos de cliente, confirmando que não mudam a estrutura SQL nem afetam registros indevidos.

TOP-02
Nos dois `__init__.py`, `JWT_SECRET_KEY` está fixo como valor literal. Se o código vazar ou for reutilizado entre ambientes, tokens podem ser assinados ou aceitos indevidamente. Mitigue carregando segredo forte por variável de ambiente ou gerenciador de segredos, com rotação. Valide iniciando a aplicação sem segredo, esperando falha, e confirmando que tokens assinados com a chave antiga são rejeitados.

TOP-03
Nos apps Flask, `SECRET_KEY` aparece como string fixa. Essa chave protege assinaturas internas, como cookies de sessão; um valor previsível facilita falsificação ou reaproveitamento entre ambientes. Mitigue usando segredo aleatório, externo ao código, diferente por ambiente e sem padrão inseguro. Valide que a aplicação recusa o valor padrão e que cookies assinados antes da rotação deixam de ser aceitos.

TOP-04
O frontend grava `currentUser` em `localStorage` e o lê no guard, serviço e interceptor. Tokens persistentes em `localStorage` ficam expostos a qualquer JavaScript executado na página. Mitigue usando cookie `HttpOnly`, `Secure` e `SameSite`, ou armazenamento em memória com renovação controlada. Valide login/logout garantindo que o token não aparece em `localStorage` e que requisições autenticadas continuam funcionando.

TOP-05
`fin-sim.service.ts` imprime o token bruto e o token decodificado no console durante login e verificação. Isso pode expor credenciais em DevTools, logs remotos ou sessões compartilhadas. Mitigue removendo logs sensíveis e usando mensagens genéricas ou mascaradas. Valide executando o fluxo de login e confirmando que console e coletores de log não recebem access token, claims completas ou dados equivalentes.

TOP-06
`settings.py` define `DEBUG = True` e `finsim_trans/__init__.py` ativa `app.debug=True`. Fora de desenvolvimento, isso pode revelar stack traces, configuração e detalhes internos. Mitigue controlando debug por ambiente, com padrão falso para implantação. Valide subindo a configuração de produção e forçando um erro: a resposta deve ser genérica, sem traceback, console interativo ou detalhes de configuração.

TOP-07
`settings.py` usa `ALLOWED_HOSTS = ["*"]`, aceitando qualquer cabeçalho Host. Isso amplia risco de abuso em geração de URLs, cache e roteamento baseado em host. Mitigue declarando apenas domínios e nomes internos esperados, carregados por configuração. Valide enviando requisição com Host não autorizado e confirmando rejeição, enquanto hosts permitidos continuam servindo a aplicação normalmente.

TOP-08
`finsim_trans/__init__.py` chama `CORS(app)` de forma global. Assim, a API tende a permitir origens amplas, aumentando exposição a chamadas cross-origin indesejadas. Mitigue restringindo origens, métodos e cabeçalhos aos clientes reais, e trate credenciais explicitamente. Valide com preflight de uma origem não confiável, confirmando ausência de permissão CORS, e com uma origem autorizada, confirmando funcionamento.

TOP-09
`settings.py` indica projeto gerado com Django 1.9.1 e usa padrões antigos como `MIDDLEWARE_CLASSES`. Isso sugere framework desatualizado, sem correções modernas e com compatibilidade limitada. Mitigue migrando para versão suportada, ajustando middleware, dependências e testes. Valide com `manage.py check`, testes funcionais do banco/site e verificação de dependências mostrando uma versão suportada do Django.

TOP-10
O interceptor lê `currentUser` do `localStorage`, faz `JSON.parse` e injeta `Authorization: Bearer` se houver qualquer valor. Não valida formato, expiração, público nem destino da requisição. Mitigue centralizando validação no serviço de autenticação e anexando token só a URLs confiáveis. Valide inserindo token malformado, expirado ou manualmente alterado no storage e confirmando que ele não é enviado.
