import sqlite3

DB_NAME = "hotel_crm.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    #Tabela de Quartos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quartos (
            numero INTEGER PRIMARY KEY,
            tipo TEXT NOT NULL,
            capacidade INTEGER NOT NULL,
            status TEXT DEFAULT 'Disponível'
        )
    """)

    #Tabela de Hóspedes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hospedes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            documento TEXT UNIQUE NOT NULL,
            tipo_documento TEXT NOT NULL,
            nome_completo TEXT NOT NULL,
            data_nascimento TEXT,
            nacionalidade TEXT,
            telefone TEXT,
            cadastro_completo INTEGER DEFAULT 0
        )
    """)

    #Tabela de Reservas
    #'nome_responsavel' se refere ao nome principal na reserva
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quarto_numero INTEGER NOT NULL,
            nome_responsavel TEXT NOT NULL,
            num_pessoas INTEGER NOT NULL,
            data_checkin_prevista TEXT NOT NULL,
            data_checkout_prevista TEXT NOT NULL,
            valor REAL NOT NULL,
            status TEXT DEFAULT 'Pendente',
            FOREIGN KEY (quarto_numero) REFERENCES quartos (numero)
        )
    """)

    #Tabela check-in (n para 1)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS checkins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reserva_id INTEGER NOT NULL,
            hospede_id INTEGER NOT NULL,
            data_hora_checkin TEXT NOT NULL,
            docs_check INTEGER DEFAULT 0,
            FOREIGN KEY (reserva_id) REFERENCES reservas (id)
            FOREIGN KEY (hospede_id) REFERENCES hospedes (id),
            UNIQUE (reserva_id, hospede_id)
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM quartos")
    if cursor.fetchone()[0] == 0:
        quartos_iniciais = []
        for i in range(101, 110):
            quartos_iniciais.append((i, "Duplo", 2))
        for qrt in (201, 205, 206, 207, 208, 209):
            quartos_iniciais.append((qrt, "Duplo", 2))
        for qrt in (202, 203, 204, 210):
            quartos_iniciais.append((qrt, "Twin", 2))

        cursor.executemany(
                "INSERT INTO quartos (numero, tipo, capacidade) VALUES (?, ?, ?)",
                quartos_iniciais
        )

    conn.commit()
    conn.close()
    print("Banco de dados inicializado com sucesso!")

if __name__ == "__main__":
        init_db()
