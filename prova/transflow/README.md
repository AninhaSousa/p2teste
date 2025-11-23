# TransFlow Backend Prototype

Este é um protótipo de backend para a startup TransFlow, simulando gerenciamento de corridas urbanas com FastAPI, FastStream, MongoDB e Redis. O sistema processa corridas de forma assíncrona, atualizando saldos de motoristas e persistindo dados via mensageria com RabbitMQ.

## Pré-requisitos
- Sistema Operacional: Windows, macOS ou Linux.
- Docker e Docker Compose: Instalados e funcionando (versão 20+ recomendada).
- Navegador: Para acessar a API e interfaces web.
- Ferramentas Opcionais: Postman ou curl para testar endpoints.
- Python 3.11 (para desenvolvimento local).

## Instalação e Execução
1. Clone o repositório e navegue para a pasta raiz.
2. Execute `docker-compose up --build` para subir todos os serviços (app, MongoDB, Redis, RabbitMQ).
3. A API estará disponível em `http://localhost:8000/docs`.
4. RabbitMQ Management: `http://localhost:15672` (user: guest, pass: guest).

## Variáveis de Ambiente (.env)
- `MONGO_URL`: MONGO_URL=mongodb://mongo:27017.
- `REDIS_URL`: REDIS_URL=redis://redis:6379.
- `RABBITMQ_URL`: RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672/.

 # Nota: Não altere essas URLs, pois correspondem aos nomes dos serviços no docker-compose.yml. Para produção, use valores seguros.

## Uso e Testes
### Endpoints da API
- **POST /corridas**: Cadastra uma corrida. Corpo: `{"motorista": "João", "valor_corrida": 50.0, "forma_pagamento": "dinheiro"}`.
- **GET /corridas**: Lista todas as corridas.
- **GET /corridas/{forma_pagamento}**: Filtra corridas por forma de pagamento.
- **GET /saldo/{motorista}**: Retorna saldo do motorista.

### Fluxo Assíncrono
1. Cadastre uma corrida via POST /corridas.
2. O producer publica o evento "corrida_finalizada" no RabbitMQ.
3. O consumer consome o evento, atualiza o saldo no Redis e confirma no MongoDB.

### Testes
- Use Postman ou curl.
- Exemplo: `curl -X POST http://localhost:8000/corridas -H "Content-Type: application/json" -d '{"motorista": "João", "valor_corrida": 50.0, "forma_pagamento": "dinheiro"}'`

## Estrutura do Projeto
- `src/`: Código fonte.
- `docker-compose.yml`: Orquestração.
- `.env`: Variáveis de ambiente.
- `requirements`: versões compativeis com o projeto.