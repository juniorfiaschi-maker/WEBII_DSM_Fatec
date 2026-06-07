"""
Título: TRABALHO EM FLASK
Descrição: Introdução dos principais conceitos do desenvolvimento web utilizando Flask 

Data: 25/05/2026

__author__ = "Jose Carlos Fiaschi Junior"
__email__ = "juniorfiaschi@gmail.com"
__turma__ = "DSM - 2º Semestre / Noturno"
__version__ = "1.0.0"
"""

from flask import Blueprint, request, jsonify

rotas = Blueprint('rotas', __name__)

# Primeira rota
@rotas.route('/message')
def mensagem():
    return "Cadastro Salvo com sucesso"


# Segunda rota
@rotas.route('/message/<status>')
def status_http(status):

    mensagens = {
        "200": "200 OK: Sucesso geral.",
        "201": "201 Created: Sucesso na criação.",
        "400": "400 Bad Request: Erro do cliente (sintaxe).",
        "401": "401 Unauthorized: Falta autenticação.",
        "404": "404 Not Found: Recurso não encontrado.",
        "500": "500 Internal Server Error: Erro no servidor."
    }

    if status in mensagens:

        return jsonify({
            "status": status,
            "mensagem": mensagens[status]
        })

    else:

        return jsonify({
            "status": status,
            "mensagem": "Status desconhecido."
        })


# Rota de login usando POST
@rotas.route('/auth/login', methods=['POST'])
def login():

    usuario = request.form.get('usuario')
    senha = request.form.get('senha')

    if usuario == "genivaldo" and senha == "jerusa":
        return "200 OK - Login realizado com sucesso"

    else:
        return "401 Unauthorized - Usuário ou senha inválidos"
    

@rotas.route('/cliente', methods=['POST'])
def validar_cliente():

    nome = request.form.get('nome')
    cpf = request.form.get('cpf')

    cpf = cpf.replace('.', '').replace('-', '')

    if len(cpf) == 11 and cpf.isdigit():

        return jsonify({
            'status': 200,
            'mensagem': '200 OK: Sucesso geral.'
        })

    else:

        return jsonify({
            'status': 400,
            'mensagem': '400 Bad Request: CPF inválido.'
        })
    

# Rota de conversão Celsius para Fahrenheit
@rotas.route('/convert/celsius/<float:temp>')
def converter_temperatura(temp):

    fahrenheit = temp * 1.8 + 32

    return jsonify({
        'status': 200,
        'celsius': temp,
        'fahrenheit': fahrenheit
    })


# Rota de busca usando querystring
@rotas.route('/search')
def buscar():

    q = request.args.get('q')

    if q:
        return f"Você pesquisou por: {q}"

    else:
        return "400 Bad Request: Parâmetro de busca obrigatório"
    

# Rota de cadastro com validação de maioridade
@rotas.route('/api/register', methods=['POST'])
def cadastrar_usuario():

    nome = request.form.get('nome')
    idade = request.form.get('idade')

    # Convertendo idade para inteiro
    idade = int(idade)

    # Verificando maioridade
    if idade < 18:

        return jsonify({
            "erro": "Cadastro permitido apenas para maiores de idade"
        }), 403

    else:

        return jsonify({
            "mensagem": f"Usuário {nome} cadastrado"
        }), 201
    

# Rota de produtos
@rotas.route('/products')
def listar_produtos():

    produtos = [
        {
            "id": 1,
            "nome": "Notebook",
            "preco": 3500
        },
        {
            "id": 2,
            "nome": "Mouse",
            "preco": 80
        },
        {
            "id": 3,
            "nome": "Teclado",
            "preco": 150
        }
    ]

    # Verifica se a lista está vazia
    if len(produtos) == 0:
        return '', 204

    # Retorna a lista em JSON
    return jsonify(produtos)

