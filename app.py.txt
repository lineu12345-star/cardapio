from flask import Flask, render_template
from flask_bootstrap import Bootstrap
import redis
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
Bootstrap(app)

# Conectar Redis
redis_client = redis.from_url(Config.REDIS_URL)

@app.route("/")
def index():
    # Contador de visitas com Redis
    visitas = redis_client.incr("visitas")
    return render_template("index.html", visitas=visitas)

if __name__ == "__main__":
    app.run(debug=True)
