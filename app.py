from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "minha_chave_super_secreta_123" # troca por qualquer coisa

# Criar banco de dados
def init_db():
    conn = sqlite3.connect('usuarios.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS usuarios
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  nome TEXT NOT NULL,
                  email TEXT UNIQUE NOT NULL,
                  senha TEXT NOT NULL)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    if 'usuario_id' in session:
        return render_template('painel.html', nome=session['nome'])
    return redirect(url_for('login'))

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = generate_password_hash(request.form['senha'])

        try:
            conn = sqlite3.connect('usuarios.db')
            c = conn.cursor()
            c.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?,?,?)", (nome, email, senha))
            conn.commit()
            conn.close()
            return redirect(url_for('login'))
        except:
            return "Email já cadastrado!"
    return render_template('cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        conn = sqlite3.connect('usuarios.db')
        c = conn.cursor()
        c.execute("SELECT * FROM usuarios WHERE email =?", (email,))
        usuario = c.fetchone()
        conn.close()

        if usuario and check_password_hash(usuario[3], senha):
            session['usuario_id'] = usuario[0]
            session['nome'] = usuario[1]
            return redirect(url_for('home'))
        else:
            return "Email ou senha inválidos"
    return render_template('login.html')

@app.route('/sair')
def sair():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)