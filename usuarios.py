from database import conectar
def listar():
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
        for usuario in usuarios:
            print("\n==================================================") 
            print(f"ID: {usuario[0]}")
            print(f"Nome: {usuario[1]}")
            print(f"Email: {usuario[2]}")
            
            print("==================================================")

        conexao.close()
    except Exception as erro:
                print("Ocorreu um erro:")
                print(erro)

def cadastrar():
                    try:
                        nome = input("Digite o nome:")
                        email = input("Digite o email:")

                        conexao = conectar()

                        cursor = conexao.cursor()

                        sql = """
                        INSERT INTO usuarios (nome, email)
                        VALUES (%s, %s)
                        """

                        valores = (nome, email)

                        cursor.execute(sql, valores)

                        conexao.commit()

                        print("/nUsuário cadastrado com sucesso!")

                        conexao.close()

                    except Exception as erro:

                        print("Ocorreu um erro:")
                        print(erro)

def atualizar():
    try:
        id_usuario = input("Digite o ID do usuário: ")

        novo_nome = input("Novo nome: ")
        novo_email = input("Novo email: ")

        conexao = conectar()

        cursor = conexao.cursor()

        sql = """
        UPDATE usuarios
        SET nome = %s,
            email = %s
        WHERE id = %s
        """

        valores = (
            novo_nome,
            novo_email,
            id_usuario
        )
        
        cursor.execute(sql, valores)

        conexao.commit()

        print("\nUsuário atualizado com sucesso!")

        conexao.close()

    except Exception as erro:

        print("Ocorreu um erro:")
        print(erro)

def excluir():

    try:

        id_usuario = input("Digite o ID do usuário que deseja excluir: ")

        conexao = conectar()

        cursor = conexao.cursor()

        sql = """
        DELETE FROM usuarios
        WHERE id = %s
        """

        cursor.execute(sql, (id_usuario,))

        conexao.commit()

        print("\nUsuário excluído com sucesso!")

        conexao.close()

    except Exception as erro:

        print("Ocorreu um erro:")
        print(erro)
