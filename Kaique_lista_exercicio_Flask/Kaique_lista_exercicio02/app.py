from flask import Flask

from paginas.paginas import paginas_bp
from rotas.rotas import rotas_bp

app = Flask(__name__)
app.register_blueprint(rotas_bp)
app.register_blueprint(paginas_bp)

if __name__ == "__main__":
    app.run(debug=True)
