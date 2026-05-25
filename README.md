# Contador de Acessos com Flask + Redis + Docker Compose

Projeto desenvolvido em Python utilizando Flask e Redis para criar um contador de acessos persistente. A aplicação incrementa automaticamente o número de visitas a cada acesso realizado na página principal, utilizando Redis como armazenamento em memória e Docker Compose para orquestração dos containers.

---

## Objetivo

Demonstrar a integração entre uma aplicação web e um banco de dados em memória utilizando containers Docker, aplicando conceitos de:

- Desenvolvimento Backend
- APIs Web
- Comunicação entre serviços
- Persistência de dados em Redis
- Containerização
- Orquestração com Docker Compose

---

## Tecnologias utilizadas

- Python 3
- Flask
- Redis
- Docker
- Docker Compose

---

## Estrutura do projeto

```bash
contador_acesso/
│
├── aplicacaoteste/
│   ├── app.py
│   ├── Dockerfile
│   ├── dependencias.txt
│   └── docker-compose.yaml
```

---

## Funcionamento

Ao acessar a rota principal (`/`):

1. A aplicação Flask recebe uma requisição HTTP.
2. O sistema se conecta ao serviço Redis.
3. O comando `INCR` incrementa automaticamente a chave `hits`.
4. O Redis retorna o valor atualizado.
5. O Flask exibe a quantidade de visitas registradas.

Exemplo de retorno:

```bash
Olá! Esta página foi visitada 15 vezes.
```

---

## Arquivos do projeto

### app.py

Arquivo principal da aplicação responsável por:

- Inicializar o servidor Flask
- Estabelecer conexão com Redis
- Criar a rota principal
- Incrementar o contador de acessos

---

### Dockerfile

Define a imagem da aplicação contendo:

- Ambiente Python
- Instalação das dependências
- Configuração do container
- Inicialização do servidor Flask

---

### dependencias.txt

Arquivo contendo as bibliotecas utilizadas:

```txt
Flask
redis
```

---

### docker-compose.yaml

Responsável por orquestrar os serviços da aplicação:

- Container da aplicação Flask
- Container Redis
- Rede interna entre serviços
- Mapeamento de portas

---

## Como executar o projeto

### Pré-requisitos

Instale:

- Docker
- Docker Compose

---

### Clonar o repositório

```bash
git clone https://github.com/seu-usuario/contador_acesso.git
```

Entre na pasta:

```bash
cd contador_acesso/aplicacaoteste
```

---

### Executar a aplicação

Suba os containers:

```bash
docker compose up --build
```

---

## Acessar aplicação

Após iniciar os containers:

```bash
http://localhost:5000
```

Ao atualizar a página, o contador será incrementado automaticamente.

---

## Exemplo de execução

Primeiro acesso:

```bash
Olá! Esta página foi visitada 1 vezes.
```

Segundo acesso:

```bash
Olá! Esta página foi visitada 2 vezes.
```

Terceiro acesso:

```bash
Olá! Esta página foi visitada 3 vezes.
```

---

## Conceitos aplicados

✔ APIs Web com Flask  
✔ Integração entre serviços  
✔ Redis como armazenamento em memória  
✔ Comunicação entre containers  
✔ Docker Compose  
✔ Persistência de dados  
✔ Desenvolvimento Backend

---

## Melhorias futuras

- Adicionar interface frontend
- Implementar métricas de acesso
- Criar múltiplas rotas
- Adicionar logs estruturados
- Configuração via variáveis de ambiente
- Implementar testes automatizados

---



Desenvolvedor com experiência em automações, dados e desenvolvimento de soluções e integrações de sistemas.
