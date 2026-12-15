import os

from flask import Flask
from redis import Redis

app = Flask(__name__)

# "db" é o nome do serviço Redis no docker-compose.yaml
redis_db = Redis(
    host=os.getenv("REDIS_HOST", "db"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)


@app.route("/")
def hello():
    # INCR cria a chave com valor 1 se ela não existir e incrementa de forma atômica
    count = redis_db.incr("hits")
    vezes = "vez" if count == 1 else "vezes"
    return f"Olá! Esta página foi visitada {count} {vezes}."


@app.route("/health")
def health():
    redis_db.ping()
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=os.getenv("FLASK_DEBUG") == "1")
