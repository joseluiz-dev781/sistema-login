from flask import Flask, render_template, request, redirect, session
import mysql.connector # TROCOU AQUI

app = Flask(__name__)
app.secret_key = 'chave_secreta_123'

# Config do MySQL - NOVA FORMA
db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='24040205Jl.', # TROCA AQUI
    database='gerenciador'
)

# ROTA LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['usuario_id'] = 1
        session['usuario'] = 'teste'
        return redirect('/tarefas')
    return '<form method=POST><button>Entrar</button></form>'

# ROTA TAREFAS - CRUD
@app.route('/tarefas', methods=['GET', 'POST'])
def tarefas():
    if 'usuario' not in session:
        return redirect('/login')

    cur = db.cursor() # TROCOU AQUI

    # CREATE
    if request.method == 'POST':
        titulo = request.form['titulo']
        cur.execute("INSERT INTO tarefas(usuario_id, titulo) VALUES(%s, %s)", (session['usuario_id'], titulo))
        db.commit() # TROCOU AQUI

    # READ
    cur.execute("SELECT * FROM tarefas WHERE usuario_id = %s", (session['usuario_id'],))
    tarefas = cur.fetchall()
    cur.close()
    return render_template('tarefas.html', tarefas=tarefas)

# DELETE
@app.route('/deletar/<int:id>')
def deletar(id):
    cur = db.cursor() # TROCOU AQUI
    cur.execute("DELETE FROM tarefas WHERE id = %s", (id,))
    db.commit() # TROCOU AQUI
    cur.close()
    return redirect('/tarefas')

if __name__ == '__main__':
    app.run(debug=True)