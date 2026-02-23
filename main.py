import os
import sqlite3
import pandas as pd

class GerenciadorUsuarios:
    def __init__(self):
        self.cria_diretorio_data()
        self.conexao = sqlite3.connect("data/dados.db")
        self.inicia_tabelas()

    ## CRIA DIRETÓRIO DO BANCO CASO NÃO EXISTA
    def cria_diretorio_data(self):
        path = os.path.abspath(os.path.curdir)
        try:
            os.mkdir(f"{path}/data")
        except Exception as e:
            return f"Falha ao criar diretório: ", e

    ## CRIA TABELAS ##
    def inicia_tabelas(self):
        cursor = self.conexao.cursor()
        cursor.execute("" \
        "CREATE TABLE IF NOT EXISTS " \
        "usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, " \
        "nome TEXT, " \
        "nascimento TEXT, " \
        "cpf TEXT, " \
        "cidade TEXT, " \
        "estado TEXT, " \
        "setor TEXT, " \
        "data_visita DEFAULT (DATETIME('now', 'localtime')))")
        self.conexao.commit()

    ## INSERE USUÁRIOS ##
    def insere_usuario(self, nome, nascimento = "2000-01-01", cpf = "Não informado", cidade = "Não informado", estado = "Não informado", setor = "Visita"):
        try:
            cursor = self.conexao.cursor()
            parametros = (nome, nascimento, cpf, cidade, estado, setor)
            cursor.execute("INSERT INTO usuarios (nome, nascimento, cpf, cidade, estado, setor) VALUES (?, ?, ?, ?, ?, ?)", parametros)
            self.conexao.commit()
            return f"Usuário {nome} inserido com sucesso!"
        except Exception as e:
            return f"Não foi possível inserir usuário no banco de dados: {e}"

    def retorna_usuarios(self):
        try:
            dataframe = pd.read_sql_query("SELECT nome, nascimento, cpf, cidade, estado, setor, data_visita FROM usuarios", self.conexao)
            return dataframe
        except Exception as e:
            return f"Falha ao retornar usuários: {e}"
            
