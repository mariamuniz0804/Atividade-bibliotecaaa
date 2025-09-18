from flask import Flask, render_template, request, redirect, url_for, flash

import fdb

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chave'

host = 'localhost'
database = r'C:\Users\Aluno\Desktop\Maria Eduarda Muniz\BANCO_Muniz\BANCO.FDB'
user = 'sysdba'
password = 'sysdba'

con = fdb.connect(host=host, database=database, user=user, password=password)


@app.route('/')
def index():
    cursor = con.cursor()
    cursor.execute("select id_livro ,  titulo, autor, ano_publicacao from livro")
    livros = cursor.fetchall()
    cursor.close()

    return  render_template( 'livros.html', livros=livros)


@app.route('/novo')
def novo():
    return render_template('novo.html', titulo='Novo Livro')

@app.route('/criar', methods=["POST"])
def criar():
    titulo = request.form['titulo']
    autor = request.form['autor']
    ano_publicado = request.form['ano_publicado']

    cursor = con.cursor()
    try:
        cursor.execute('SELECT 1 FROM livro WHERE livro.TITULO = ?', (titulo,))
        if cursor.fetchone():
            flash('Esse livro já está cadastrado')
            return redirect(url_for('novo'))
        cursor.execute("insert into livro(titulo, autor, ano_publicacao) values (?, ?, ?)",
                 (titulo, autor, ano_publicado))

        con.commit()

    finally:
        cursor.close()
    flash('O livro foi cadastrado com sucesso')
    return redirect(url_for('index'))



@app.route('/atualizar')
def atualizar():
    return render_template('editar.html', titulo='Editar Livro')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cursor = con.cursor()
    cursor.execute("select id_livro, titulo, autor, ano_publicacao from livro where id_livro = ?", (id,))
    livro = cursor.fetchone()

    if not livro:
        cursor.close()
        flash("Livro não foi encontrado")
        return redirect(url_for('index'))

    if request.method == 'POST':
        titulo = request.form['titulo']
        autor = request.form['autor']
        ano_publicado = request.form['ano_publicado']

        cursor.execute('update livro set titulo = ?, autor = ?, ano_publicacao = ? where id_livro = ?',
                     (titulo, autor, ano_publicado, id))
        con.commit()
        flash('Livro atualizado com sucesso')
        return redirect(url_for('index'))
    cursor.close()
    return render_template('editar.html', livro=livro, titulo='Editar livro')

@app.route('/deletar/<int:id>', methods=('POST',))
def deletar(id):
    cursor = con.cursor()  # Abre o cursor

    try:
        cursor.execute('DELETE FROM livro WHERE id_livro = ?', (id,))
        con.commit()  # Salva as alterações no banco de dados
        flash('Livro excluído com sucesso!', 'success')  # Mensagem de sucesso
    except Exception as e:
        con.rollback()  # Reverte as alterações em caso de erro
        flash('Erro ao excluir o livro.', 'error')  # Mensagem de erro
    finally:
        cursor.close()  # Fecha o cursor independentemente do resultado

    return redirect(url_for('index'))  # Redireciona para a página principal




@app.route('/usuario')
def usuario():
    cursor = con.cursor()
    cursor.execute("select id_usuario, nome, email, senha from usuario")
    usuarios = cursor.fetchall()
    cursor.close()

    return  render_template( 'usuario.html',usuarios=usuarios)



@app.route('/novo_usuario')
def novo_usuario():
    return render_template('novo_usuario.html', titulo='Novo Usuário')

@app.route('/criar_usuario', methods=["POST"])
def criar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha']

    cursor = con.cursor()
    try:
        cursor.execute('select 1 from usuario where usuario.nome = ?', (nome,))
        if cursor.fetchone():
            flash('Esse usuário já está cadastrado')
            return redirect(url_for('novo_usuario'))
        cursor.execute("insert into usuario(nome, email, senha) values (?, ?, ?)",
                 (nome, email, senha))

        con.commit()

    finally:
        cursor.close()
    flash('Usuário foi cadastrado com sucesso')
    return redirect(url_for('index'))



@app.route('/atualizar_usuario')
def atualizar_usuario():
    return render_template('editar_usuario.html', titulo='Editar Usuário')

@app.route('/editar_usuario/<int:id>', methods=['GET', 'POST'])
def editar_usuario(id):
    cursor = con.cursor()
    cursor.execute("select id_usuario, nome, email, senha from usuario where id_usuario = ?", (id,))
    usuario = cursor.fetchone()

    if not usuario:
        cursor.close()
        flash("Usuário não foi encontrado")
        return redirect(url_for('index'))

    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']

        cursor.execute('update usuario set nome = ?, email = ?, senha = ? where id_usuario = ?',
                     (nome, email, senha, id))
        con.commit()
        flash('Usuário atualizado com sucesso')
        return redirect(url_for('index'))
    cursor.close()
    return render_template('editar_usuario.html', usuario=usuario, nome='Editar usuário')

@app.route('/deletar_usuario/<int:id>', methods=('POST',))
def deletar_usuario(id):
    cursor = con.cursor()  # Abre o cursor

    try:
        cursor.execute('DELETE FROM usuario WHERE id_usuario = ?', (id,))
        con.commit()  # Salva as alterações no banco de dados
        flash('Usuário excluído com sucesso!', 'success')  # Mensagem de sucesso
    except Exception as e:
        con.rollback()  # Reverte as alterações em caso de erro
        flash('Erro ao excluir o usuário.', 'error')  # Mensagem de erro
    finally:
        cursor.close()  # Fecha o cursor independentemente do resultado

    return redirect(url_for('index'))  # Redireciona para a página principal





@app.route('/login/<int:id>', methods=('POST',))
def login():

    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

    cursor = con.cursor()
    cursor.execute("select id_usuario, nome from usuario  where email = ? and senha  = ?", (email,senha))
    usuario = cursor.fetchone()
    cursor.close()

    if usuario


if __name__ == '__main__':
    app.run(debug=True)
