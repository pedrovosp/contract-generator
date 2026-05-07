import sqlite3
import os
from datetime import datetime


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    project_root = os.path.abspath(os.path.join(base_dir, ".."))
    db_path = os.path.join(project_root, "Database", "clientes.db")

    return db_path

def create_sheet():
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        endereco TEXT,
        nome TEXT,
        cpf TEXT,
        rg TEXT,
        telefone TEXT,
        unidade TEXT,
        energia TEXT,
        data_inicial TEXT,
        dia_vencimento TEXT,
        arquivo_contrato TEXT
    )
    """)
    file_row(cursor)

    conn.commit()
    conn.close()

def save_client(client):
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO clientes (endereco, nome, cpf, rg, telefone, unidade, energia, data_inicial, dia_vencimento) VALUES (?,?,?,?,?,?,?,?,?)
    """, (
        client["endereco"],
        client["nome"],
        client["cpf"],
        client["rg"],
        client["telefone"],
        client["unidade"],
        client["energia"],
        client["data_inicial"],
        client["dia_vencimento"],
    ))
    conn.commit()
    conn.close()

def delete_client(client_id):
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()

    cursor.execute("DELETE FROM clientes WHERE id = ?", (client_id,))

    conn.commit()
    conn.close()

def search_client(client_id):
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clientes WHERE id = ?", (client_id,))
    client = cursor.fetchone()

    conn.close()
    return client

def client_list():
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clientes")
    data = cursor.fetchall()

    conn.close()
    return data

def file_row(cursor):
    cursor.execute("PRAGMA table_info(clientes)")
    rows = [col[1] for col in cursor.fetchall()]

    if "arquivo_contrato" not in rows:
        cursor.execute("ALTER TABLE clientes ADD COLUMN arquivo_contrato TEXT")


