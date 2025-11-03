from flask import Flask
from random import randrange

app = Flask(__name__)

creditos = {
    "autor":"Prof.",
    "data":"03/11/2025",
    "local":"SENAC Tech"
}

usuarios = {
    'ana': {
        "login":"aninha",
        "email":"aninha@email.com"
    },
    'barbara':{
        "login":"barbie",
        "email":"barbie@email.com"
    },
    'clarisse':{
        "login":"cla",
        "email":"cla@email.com"
    },
    'denise':{
        "login":"de",
        "email":"denise@email.com"
    },
    'erica':{
        "login":"kika",
        "email":"kika@email.com"
    },
    'flavia':{
        "login":"fla",
        "email":"fla@email.com"
    },
    'graziela':{
        "login":"preta",
        "email":"preta@email.com"
    }
}

@app.route("/usuario/<nome>")
def get_usuario(nome):
    pagina = f'''
    <!DOCTYPE html>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
    <h2>Usuário ({nome})</h2>
    <ul>
    <li>Login: {usuarios[nome]["login"]}</li>
    <li>Email: {usuarios[nome]["email"]}</li>
    </ul>
    '''
    return pagina

@app.route("/oi/<nome>")
def get_oi(nome):
    return f"<h2>Oi, {nome}</h2>"

@app.route("/usuarios")
def get_usuarios():
    nomes = str()
    for nome in usuarios:
        nomes += f"<li>{nome}</li>\n"

    pagina = f'''
    <!DOCTYPE html>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
    <h2>Usuários</h2>
    <ol>
    {nomes}
    </ol>
    '''

    return pagina



@app.route("/dizoi20x")
def get_dizoi20():

    oi20x = str()
    for i in range(20):
        oi20x += "<li>Oi</li>\n"

    pagina = f'''
    <!DOCTYPE html>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
    <h2>Oi 20x</h2>
    <ol>
    {oi20x}
    </ol>
    '''

    return pagina

@app.route("/creditos")
def get_creditos():
    return f'''
    <!DOCTYPE html>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
    <h2>Créditos</h2>
    <ul>
        <li>{creditos["autor"]}</li>
        <li>{creditos["data"]}</li>
        <li>{creditos["local"]}</li>
    </ul>

'''

@app.route("/d20")
def get_d20():
    return f'''
    <!DOCTYPE html>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
    <p>D20 = {randrange(1,20)}</p>
    <a href="/d20">Rolar D20</a>
    - <a href="/d6">Rolar D6</a>
    '''

@app.route("/d6")
def get_d6():
    return f'''
    <!DOCTYPE html>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
    <p>D6 = {randrange(1,6)}</p>
    <a href="/d20">Rolar D20</a>
    - <a href="/d6">Rolar D6</a>
    '''

@app.route("/")
def get_home():
    return f'''
<!DOCTYPE html>
<link rel="stylesheet" href="https://cdn.simplecss.org/simple.css">
<h2>Rolar dados</h2>
<a href="/d20">Rolar D20</a>
- <a href="/d6">Rolar D6</a>
'''