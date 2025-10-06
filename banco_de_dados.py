import sqlite3

# Conexão com o banco de dados
conn = sqlite3.connect("biblioteca.db")
cursor = conn.cursor()

# 1️⃣ CREATE - Criação das tabelas
cursor.execute("""
CREATE TABLE IF NOT EXISTS autores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    nacionalidade TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    ano INTEGER,
    id_autor INTEGER,
    FOREIGN KEY (id_autor) REFERENCES autores(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS emprestimos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_livro INTEGER,
    nome_aluno TEXT,
    data_emprestimo TEXT,
    data_devolucao TEXT,
    FOREIGN KEY (id_livro) REFERENCES livros(id)
)
""")

# 2️⃣ INSERT - Inserir dados nas tabelas
cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ("Machado de Assis", "Brasileiro"))
cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ("J.K. Rowling", "Britânica"))

cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ("Dom Casmurro", 1899, 1))
cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ("Harry Potter", 1997, 2))

cursor.execute("INSERT INTO emprestimos (id_livro, nome_aluno, data_emprestimo, data_devolucao) VALUES (?, ?, ?, ?)", 
               (1, "Carlos", "2025-10-05", "2025-10-20"))

# 3️⃣ SELECT - Consultar dados
print("\n📚 Livros cadastrados:")
cursor.execute("""
SELECT livros.titulo, autores.nome, livros.ano
FROM livros
JOIN autores ON livros.id_autor = autores.id
ORDER BY livros.ano ASC
""")
for linha in cursor.fetchall():
    print(linha)

# 4️⃣ UPDATE - Atualizar dados
print("\n✏️ Atualizando nacionalidade de 'Machado de Assis'...")
cursor.execute("UPDATE autores SET nacionalidade = ? WHERE nome = ?", ("Brasileira", "Machado de Assis"))

# 5️⃣ DELETE - Excluir registros
print("\n🗑️ Removendo empréstimo do aluno 'Carlos'...")
cursor.execute("DELETE FROM emprestimos WHERE nome_aluno = ?", ("Carlos",))

# Verificando se o DELETE funcionou
cursor.execute("SELECT * FROM emprestimos")
print("\n📄 Empréstimos restantes:", cursor.fetchall())

# Confirmar alterações
conn.commit()
conn.close()
