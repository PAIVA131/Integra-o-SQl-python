import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv  # Importante para segurança

# Carrega as credenciais do arquivo .env (crie um arquivo .env com DB_PASS, etc)
load_dotenv()

class BdTeste:
    def __init__(self, host, user, password, database):
        self.config = {
            'host': host,
            'user': user,
            'password': password,
            'database': database
        }
        
    def conectar_banco(self):
        try:
            return mysql.connector.connect(**self.config)
        except Error as erro:
            print(f"erro ao conectar: {erro}")
            return None

    def inserir_aluno(self, Anome, Matricula, sexo, curso):
        # Para automatizar, transformamos os parâmetros em uma lista para o executemany
        return self.inserir_muitos_alunos([(Anome, Matricula, sexo, curso)])

    def inserir_muitos_alunos(self, lista_alunos):
        """ NOVO MÉTODO: Essencial para automação (insere vários de uma vez) """
        conexao = self.conectar_banco()
        if conexao is None: return False
        try:
            cursor = conexao.cursor()
            sql = "INSERT INTO alunos (Anome, Matricula, sexo, curso) VALUES (%s, %s, %s, %s)"
            cursor.executemany(sql, lista_alunos) # Otimizado para automação
            conexao.commit()
            print(f"{cursor.rowcount} alunos processados com sucesso.")
            return True
        except Error as erro:
            print(f"erro ao inserir: {erro}")
            conexao.rollback()
            return False
        finally:
            cursor.close()
            conexao.close()

    def inserir_professor(self, pnumero, pnome, departamento):
        conexao = self.conectar_banco()
        if conexao is None: return False
        try:
            cursor = conexao.cursor()
            sql = """INSERT INTO professor (pnumero, pnome, departamento) VALUES (%s,%s, %s)"""
            cursor.execute (sql,(pnumero, pnome, departamento))
            conexao.commit()
            print (f"O professor {pnome} foi inserido com sucesso")
            return True
        except Error as erro:
            print (f"erro ao inserir: {erro}")
            conexao.rollback()
            return False
        finally:
            cursor.close()
            conexao.close()
    
    def inserir_historico(self, Matricula, tnumero, nota):
        conexao = self.conectar_banco()
        if conexao is None: return False
        try:
            cursor = conexao.cursor()
            sql = """INSERT INTO historico (Matricula, tnumero, nota) VALUES (%s,%s, %s)"""
            cursor.execute(sql,(Matricula, tnumero, nota))
            conexao.commit()
            print (f"O historico foi inserido com sucesso")
            return True
        except Error as erro:
            print (f"erro ao inserir: {erro}")
            conexao.rollback()
            return False
        finally:
            cursor.close()
            conexao.close()
    
    def criar_tabela(self):
        conexao = self.conectar_banco()
        if conexao:
            cursor = conexao.cursor()
            sql = """
            CREATE TABLE IF NOT EXISTS alunos (
                Anome varchar (1000) not null,
                Matricula int  not null primary key,
                sexo varchar (20),
                curso varchar (100) 
                )
            """
            cursor.execute(sql)
            conexao.commit()
            cursor.close()
            conexao.close()
            print("Tabela criada!")
   
    def listar_todos(self):
        conexao = self.conectar_banco()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT * FROM Alunos ORDER BY Anome")
            alunos = cursor.fetchall()
            cursor.close()
            conexao.close()
            return alunos
        return []
    
    def listar_professores(self):
        conexao = self.conectar_banco()
        if conexao:
            cursor = conexao.cursor()
            cursor.execute("SELECT pnome, departamento FROM professor ORDER BY pnome")
            professores = cursor.fetchall()
            cursor.close()
            conexao.close()
            return professores
        return []

if __name__ == "__main__":
    # Agora as informações sensíveis vêm do ambiente, não ficam expostas no código
    gerenciador = BdTeste(
       host=os.getenv('DB_HOST'),
       user=os.getenv('DB_USER'),
       password=os.getenv('DB_PASS'), # Valor padrão se o .env não existir
       database=os.getenv('DB_NAME')
    )
   
    # Exemplo de Automação: Imagine que você leu esses dados de um CSV
    lista_automatizada = [
        ("Pedro luiz", 102244598, "Masculino", "dados"),
        ("Maria antonia", 102244599, "Feminino", "Medicina")
    ]
    
    # Inserir alunos de uma vez
    gerenciador.inserir_muitos_alunos(lista_automatizada)
    
 
    print("\nTodos os alunos:")
    for aluno in gerenciador.listar_todos():
        print(aluno)
    
    print ("\ntodos os professores")
    for professor in gerenciador.listar_professores():
        print(professor)