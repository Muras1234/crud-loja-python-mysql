import mysql.connector
import os

os.system("cls" if os.name == "nt" else "clear")

db_configuracao = {
    "host": "localhost",
    "user": "root",
    "password": "mysql",
    "database": "loja"
}

conexao = None
cursor = None

try:
    conexao = mysql.connector.connect(**db_configuracao)
    cursor = conexao.cursor()

    print("""Loja de pc""")

    while True:
        print("\n" + "*" * 50)
        print("1 - Adicionar Produto")
        print("2 - Atualizar Produto")
        print("3 - Apagar Produto")
        print("4 - Listar Produtos")
        print("5 - Cadastrar Funcionário")
        print("6 - Listar Funcionários")
        print("7 - Apagar Funcionário")
        print("8 - Sair")
        print("*" * 50)

        while True:
            try:
                opcao = int(input("Escolha uma opção: "))
                if opcao < 1 or opcao > 8:
                    print("Opção inválida... tente novamente!")
                else:
                    break
            except ValueError:
                print("Digite um número válido!")

        if opcao == 1:
            nome = input("Nome do produto: ")
            descricao = input("Descrição do produto: ")
            preco = float(input("Preço do produto: R$"))
            query = "INSERT INTO produtos(nome_produto, descricao, preco) VALUES (%s, %s, %s)"
            cursor.execute(query, (nome, descricao, preco))
            conexao.commit()
            print("Produto adicionado com sucesso!")

        elif opcao == 2:
            cursor.execute("SELECT * FROM produtos")
            produtos = cursor.fetchall()
            for p in produtos:
                print(f"ID: {p[0]} | Nome: {p[1].center(20)} | Desc: {p[2].center(30)} | Preço: R${p[3]}")
            id_prod = int(input("Digite o ID do produto que deseja atualizar: "))
            nome = input("Novo nome do produto: ")
            descricao = input("Nova descrição: ")
            preco = float(input("Novo preço: R$"))
            query = "UPDATE produtos SET nome_produto=%s, descricao=%s, preco=%s WHERE id=%s"
            cursor.execute(query, (nome, descricao, preco, id_prod))
            conexao.commit()
            print("Produto atualizado com sucesso!")

        elif opcao == 3:
            cursor.execute("SELECT * FROM produtos")
            produtos = cursor.fetchall()
            for p in produtos:
                print(f"ID: {p[0]} | Nome: {p[1].center(20)} | Desc: {p[2].center(30)} | Preço: R${p[3]}")
            id_prod = int(input("Digite o ID do produto que deseja apagar: "))
            query = "DELETE FROM produtos WHERE id=%s"
            cursor.execute(query, (id_prod,))
            conexao.commit()
            print("Produto apagado com sucesso!")

        elif opcao == 4:
            cursor.execute("SELECT * FROM produtos")
            produtos = cursor.fetchall()
            for p in produtos:
                print(f"ID: {p[0]} | Nome: {p[1].center(20)} | Desc: {p[2].center(30)} | Preço: R${p[3]}")

        elif opcao == 5:
            nome = input("Nome do funcionário: ")
            sobrenome = input("Sobrenome: ")
            cidade = input("Cidade: ")
            query = "INSERT INTO funcionarios(nome, sobrenome, cidade) VALUES (%s, %s, %s)"
            cursor.execute(query, (nome, sobrenome, cidade))
            conexao.commit()
            print("Funcionário cadastrado com sucesso!")

        elif opcao == 6:
            cursor.execute("SELECT * FROM funcionarios")
            funcionarios = cursor.fetchall()
            for f in funcionarios:
                print(f"ID: {f[0]} | Nome: {f[1]} | Sobrenome: {f[2]} | Cidade: {f[3]}")

        elif opcao == 7:
            cursor.execute("SELECT * FROM funcionarios")
            funcionarios = cursor.fetchall()
            for f in funcionarios:
                print(f"ID: {f[0]} | Nome: {f[1]} | Sobrenome: {f[2]} | Cidade: {f[3]}")
            id_func = int(input("Digite o ID do funcionário que deseja apagar: "))
            query = "DELETE FROM funcionarios WHERE id=%s"
            cursor.execute(query, (id_func,))
            conexao.commit()
            print("Funcionário apagado com sucesso!")

        elif opcao == 8:
            break

    print("Programa encerrado com sucesso!")

except mysql.connector.Error as erro:
    print(f"Erro no banco de dados: {erro}")

finally:
    if cursor is not None:
        cursor.close()
    if conexao is not None:
        conexao.close()