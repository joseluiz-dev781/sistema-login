# Sistema de Login e CRUD com Flask + MySQL

Sistema web simples de autenticação e gerenciamento de tarefas, desenvolvido em Python com Flask e banco de dados MySQL.  
Feito como Projeto 1 de portfólio para demonstrar domínio de Backend, CRUD e autenticação.

## 🚀 Funcionalidades

- **Autenticação de Usuários**: Cadastro e Login com senha criptografada usando `werkzeug.security`
- **CRUD Completo**: Criar, Ler, Atualizar e Deletar tarefas
- **Controle por Usuário**: Cada usuário só vê e edita as próprias tarefas
- **Banco de Dados**: MySQL com 2 tabelas: `users` e `tasks`
- **Templates**: HTML com Jinja2

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3, Flask
- **Banco de Dados**: MySQL 8.0
- **Conexão DB**: mysql-connector-python
- **Frontend**: HTML5, CSS3, Jinja2
- **Segurança**: Werkzeug para hash de senha

## ⚙️ Como Rodar o Projeto Localmente

### 1. Pré-requisitos
- Python 3.10+
- MySQL Server instalado e rodando
- Git

### 2. Clone o repositório
```bash
git clone https://github.com/joseluiz-dev781/sistema-crud-tarefas.git
cd sistema-crud-tarefas
Crie e ative o ambiente virual
python -m venv
venv\Scripts\activate
Instale as dependencias
pip install flask mysql-connector-python
Configure o banco de dados
1 Acesse o MySQL: mysql -u root -p
2 Rode o script SQL abaixo:
CREATE DATABASE sistema_login;
USE sistema_login;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    content VARCHAR(255) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
Configure a conexão
No app.py, altere os dados do banco se necessário:
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sua_senha",
    database="sistema_login"
)
Rode a aplicação
python app.py
