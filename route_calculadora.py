# # from flask import Flask 

# # app = Flask(__name__)

# # @app.route('/')
# # def inicio():
# #     return "Seja bem-vindo!"

# # @app.route('/calculadora/soma/<int:a>/<int:b>')
# # def soma(a,b):
# #     return {'resultado': a+b}


# # @app.route('/calculadora/subtracao/<int:a>/<int:b>')
# # def subtracao(a, b):
# #     return {'resultado': a-b}


# # @app.route('/calculadora/divisao/<int:a>/<int:b>')
# # def divisao(a, b):
# #     if b == 0:
# #         return {'erro': 'Divisão por zero não é permitida'}     
# #     else:
# #         return {'resul tado': a/b}  


# # @app.route('/calculadora/multiplicacao/<int:a><int:b>')
# # def multiplicacao(a, b):
# #     return {'resultado': a*b}

# # if __name__ == '__main__':
# #     app.run(debug=True)
# from flask import Flask

# app = Flask(__name__)

# @app.route('/')
# def inicio():
#     return '''
#     <h1>Bem-vindo à Calculadora Flask!</h1>
#     <p>Use as rotas abaixo para calcular:</p>
#     <ul>
#         <li>/soma/&lt;a&gt;/&lt;b&gt;</li>
#         <li>/subtracao/&lt;a&gt;/&lt;b&gt;</li>
#         <li>/multiplicacao/&lt;a&gt;/&lt;b&gt;</li>
#         <li>/divisao/&lt;a&gt;/&lt;b&gt;</li>
#     </ul>
#     <p>Exemplo: <a href="/soma/10/5">/soma/10/5</a></p>
#     '''

# @app.route('/soma/<int:a>/<int:b>')
# def soma(a, b):
#     resultado = a + b
#     return f"<h2>Resultado da soma: {resultado}</h2>"

# @app.route('/subtracao/<int:a>/<int:b>')
# def subtracao(a, b):
#     resultado = a - b
#     return f"<h2>Resultado da subtração: {resultado}</h2>"

# @app.route('/multiplicacao/<int:a>/<int:b>')
# def multiplicacao(a, b):
#     resultado = a * b
#     return f"<h2>Resultado da multiplicação: {resultado}</h2>"

# @app.route('/divisao/<int:a>/<int:b>')
# def divisao(a, b):
#     if b == 0:
#         return "<h2>Erro: divisão por zero não é permitida!</h2>"
#     resultado = a / b
#     return f"<h2>Resultado da divisão: {resultado}</h2>"

# if __name__ == '__main__':
#     app.run(debug=True)
from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return '''
    <h1>Bem-vindo à Calculadora do PROCÓPIO em Flask!</h1>
        <h3>Vai Corinthians☠️⚰️</h3>
    <p>Use as rotas abaixo para calcular:</p>
        <p>Exemplo:</p>
    <ul>
        <li>/soma/7/7</li>
        <li>/subtracao/7/7</li>
        <li>/multiplicacao/7/7</li>
        <li>/divisao/7/7</li>
    </ul>
'''

@app.route('/soma/<int:a>/<int:b>')
def soma(a, b):
    resultado = a + b
    return f"<h2>Resultado da soma: {resultado}</h2>"

@app.route('/subtracao/<int:a>/<int:b>')
def subtracao(a, b):
    resultado = a - b
    return f"<h2>Resultado da subtração: {resultado}</h2>"

@app.route('/multiplicacao/<int:a>/<int:b>')
def multiplicacao(a, b):
    resultado = a * b
    return f"<h2>Resultado da multiplicação: {resultado}</h2>"

@app.route('/divisao/<int:a>/<int:b>')
def divisao(a, b):
    if b == 0:
        return "<h2>Erro: divisão por zero não é permitida!</h2>"
    resultado = a / b
    return f"<h2>Resultado da divisão: {resultado}</h2>"

if __name__ == '__main__':
    app.run(debug=True)
