import mysql.connector
from mysql.connector import Error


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

    def inserir_aluno(self,Anome, Matricula, sexo, curso):
        conexao = self.conectar_banco()

        if conexao is None:
            return False
        try:
            cursor = conexao.cursor()
            sql = """INSERT INTO alunos (Anome, Matricula, sexo, curso) VALUES (%s,%s, %s, %s)"""
            cursor.execute (sql, (Anome, Matricula, sexo, curso))
            conexao.commit()
            print (f"Aluno '{Anome}' inserido com sucesso")
            return True
                 
        except Error as erro:
            print (f"erro ao inserir: {erro}")
            conexao.rollback()
            return False
        finally:
            cursor.close()
            conexao.close()
    
    def inserir_professor(self, pnumero, pnome, departamento):
        conexao = self.conectar_banco()
        
        if conexao is None:
            return False
        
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
        
        if conexao is None:
            return False
        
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
            alunos = cursor.fetchall()
            cursor.close()
            conexao.close()
            return alunos
        return []

if __name__ == "__main__":
    gerenciador = BdTeste(
       host="localhost",
        user="root",
        password="LfP830688*",
        database="faculdade"
    )
    """  #inserir historico do alunos
    gerenciador.inserir_historico (202234567, 1, 9.5)"""
   
    #inserir alunos e professores
    gerenciador.inserir_aluno("Rayssa Rachel", 102244579, "Feminino", "Biomedicina")
    gerenciador.inserir_professor(1236, "Weber", "Analise exploratoria de dados")
 
    #listar todos os alunos
    print("\nTodos os alunos:")
    for alunos in gerenciador.listar_todos():
        print(alunos)
    
    print ("\ntodos os professores")
    for professor in gerenciador.listar_professores():
        print(professor)