# Contador de Acessos — Flask + Redis + Docker Compose

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3-000000?logo=flask&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white)

Aplicação web que conta quantas vezes a página foi visitada. O Flask recebe a requisição, o Redis guarda o contador e o Docker Compose sobe os dois serviços juntos, com volume para o valor sobreviver a um `docker compose down`.

É um projeto pequeno, feito para praticar comunicação entre containers e persistência de dados.

## Como funciona

```text
Navegador ──► web (Flask :5000) ──► db (Redis :6379)
                                     INCR hits
```

1. A rota `/` executa `INCR hits` no Redis (operação atômica, cria a chave se não existir).
2. O Flask devolve a contagem atualizada.
3. O volume `redis-data` mantém o valor entre reinicializações.

## Como rodar

Pré-requisito: Docker com Docker Compose.

```bash
git clone https://github.com/enzonagashima/access-counter.git
cd access-counter/aplicacaoteste
docker compose up --build
```

Acesse **http://localhost:8080** e atualize a página:

```text
Olá! Esta página foi visitada 1 vez.
Olá! Esta página foi visitada 2 vezes.
```

### Rotas

| Rota      | Descrição                                   |
| --------- | ------------------------------------------- |
| `/`       | Incrementa e mostra o contador              |
| `/health` | Verifica se a aplicação alcança o Redis     |

### Variáveis de ambiente

| Variável      | Padrão | Uso                         |
| ------------- | ------ | --------------------------- |
| `REDIS_HOST`  | `db`   | Host do Redis               |
| `REDIS_PORT`  | `6379` | Porta do Redis              |
| `FLASK_DEBUG` | —      | `1` liga o modo debug       |

## Estrutura

```text
aplicacaoteste/
├── app.py               # Aplicação Flask
├── requirements.txt     # Dependências Python
├── Dockerfile           # Imagem da aplicação
└── docker-compose.yaml  # Orquestra web + Redis
```

## Próximos passos

- Testes automatizados com `pytest` e `fakeredis`
- Contador por rota
- Pipeline de CI com GitHub Actions

---

Feito por [Enzo Hideki](https://github.com/enzonagashima).
