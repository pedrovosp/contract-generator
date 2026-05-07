import sqlite3
import os

db_path = os.path.join("Database", "clientes.db")

migration_sql = """
    BEGIN TRANSACTION;

    CREATE TABLE clientes_nova(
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
    );
               
    INSERT INTO clientes_nova(
        id, endereco, nome, cpf, rg, telefone, unidade, energia, data_inicial, dia_vencimento, arquivo_contrato
    )
    SELECT
        id, endereco, nome, cpf, rg, telefone, unidade, energisa, data_inicial, dia_vencimento, arquivo_contrato
    FROM clientes;
    
    DROP TABLE clientes;
               
    ALTER TABLE clientes_nova RENAME TO clientes;
               
    COMMIT;
"""
try:    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.executescript(migration_sql)

    print("Migração concluída com sucesso.")

except sqlite3.Error as e:
    print("Erro durante a migração:", e)

finally:
    if conn in locals():
        conn.close()


