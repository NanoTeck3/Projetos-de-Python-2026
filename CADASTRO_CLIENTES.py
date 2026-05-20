import sqlite3
# inicializar banco de dados
def inicializar_banco():
    conexao = sqlite3.connect('clientes.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            telefone TEXT NOT NULL,
            cpf TEXT NOT NULL,
            data_cadastro TEXT DEFAULT (datetime('now', 'localtime'))
            )
    ''')
    conexao.commit()
    conexao.close()

# Função para cdastrar cliente
def cadastro_clientes(nome, email, telefone, cpf):
    #global conexao
    try:
        conexao = sqlite3.connect('clientes.db')
        cursor = conexao.cursor()
        cursor.execute('''
            INSERT INTO clientes(nome, email, telefone, cpf)
            VALUES (?, ?, ?, ?)
        ''',(nome, email, telefone, cpf))
        conexao.commit()
        print('Cliente cadastrado com sucesso!')
    except sqlite3.IntegrityError:
        print("CPF já cadastrado.")
    finally:
        conexao.close()

# Listar todos os Clientes
def listar_clientes():
    conexao = sqlite3.connect('clientes.db')
    cursor = conexao.cursor()
    cursor.execute('SELECT * FROM clientes')
    clientes = cursor.fetchone()
    conexao.close()

    if clientes:
        print(f"\nID: {clientes[0]}\nNome: {clientes[1]}\nEmail: {clientes[2]}\nTelefone:{clientes[3]}\nCPF:{clientes[4]}")
        print("-"*40)
    else:
        print("Nenhum cliente cadastrado.")

# Buscar clientes por CPF
def buscar_client_por_cpf(cpf):
    conexao = sqlite3.connect('clientes.db')
    cursor = conexao.cursor()
    cursor.execute('SELECT * FROM clientes WHERE cpf=?',(cpf,))
    clientes = cursor.fetchone()
    conexao.close()
    if clientes:
        print(f"\nID: {clientes[0]}\nNome: {clientes[1]}\nEmail: {clientes[2]}\nTelefone:{clientes[3]}\nCPF:{clientes[4]}")
    else:
        print("Nenhum cliente cadastrado.")

# Atualizar Cliente
def atualizar_cliente(cpf, novo_nome, novo_email, novo_telefone):
    conexao = sqlite3.connect('clientes.db')
    cursor = conexao.cursor()
    cursor.execute('''
    UPDATE clientes
    SET nome=?, email=?, telefone=?
     WHERE cpf=?
    ''',(novo_nome, novo_email, novo_telefone, cpf))
    conexao.commit()
    if cursor.rowcount == 0:
        print("Cliente não encontrado!")
    else:
        print("Cliente atualizado com sucesso!")
    conexao.close()

# Excluir cliente de bd
def deletar_cliente(cpf):
    conexao = sqlite3.connect('clientes.db')
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM clientes WHERE cpf=?',(cpf,))
    conexao.commit()
    if cursor.rowcount == 0:
        print("Cliente não encontrado!")
    else:
        print("Cliente deletado com sucesso!")
    conexao.close()

def menu():
    inicializar_banco()
    while True:
        print("-"*40)
        print("[1] Cadastrar cliente")
        print("[2] Listar clientes")
        print("[3] Buscar cliente")
        print("[4] Atualizar cliente")
        print("[5] Deletar cliente")
        print("[6] Sair")
        print("-"*40)

        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            telefone = input("Telefone: ")
            cpf = input("CPF: ")
            cadastro_clientes(nome, email, telefone, cpf)
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            cpf = input("CPF: ")
            buscar_client_por_cpf(cpf)
        elif opcao == "4":
            cpf = input("CPF: ")
            novo_nome = input("novo Nome: ")
            novo_email = input("novo Email: ")
            novo_telefone = input("novo Telefone: ")
            atualizar_cliente(cpf, novo_nome, novo_email, novo_telefone)
        elif opcao == "5":
            cpf = input("CPF: ")
            deletar_cliente(cpf)
        elif opcao == "6":
            print("Saindo do sistema...")
            break
        else:
            print("opcao invalida!")

# Execução principal
if __name__ == "__main__":
    menu()