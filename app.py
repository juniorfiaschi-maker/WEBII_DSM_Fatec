from flask import Flask
from rotas import rotas
from paginas import paginas

# Criando a aplicação Flask
app = Flask(__name__)

# Registrando a blueprint
app.register_blueprint(rotas)
app.register_blueprint(paginas)

# Executando o servidor
if __name__ == '__main__':
    app.run(debug=True)

