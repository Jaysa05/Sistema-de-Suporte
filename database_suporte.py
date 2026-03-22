import sqlite3

class BancoSuporte:
    def __init__(self):
        self.conexao = sqlite3.connect("sistema_suporte.db")
        self.cursor = self.conexao.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente TEXT,
                equipamento TEXT,
                problema TEXT,
                status TEXT DEFAULT 'Pendente'
            )
        """)
        self.conexao.commit()

    def abrir_ticket(self, cliente, equipamento, problema, status='Pendente'):
        self.cursor.execute("INSERT INTO tickets (cliente, equipamento, problema, status) VALUES (?, ?, ?, ?)",
                            (cliente, equipamento, problema, status))
        self.conexao.commit()

    def listar_todos(self):
        self.cursor.execute("SELECT * FROM tickets")
        return self.cursor.fetchall()

    def atualizar_status(self, id_ticket, novo_status):
        self.cursor.execute("UPDATE tickets SET status = ? WHERE id = ?",
                            (novo_status, id_ticket))
        self.conexao.commit()
        
    def deletar_ticket(self, id_ticket):
        # Funcionalidade extra: deletar um ticket
        self.cursor.execute("DELETE FROM tickets WHERE id = ?", (id_ticket,))
        self.conexao.commit()

    def buscar_por_cliente(self, nome_cliente):
        # Funcionalidade extra: buscar por nome do cliente
        self.cursor.execute("SELECT * FROM tickets WHERE cliente LIKE ?", ('%' + nome_cliente + '%',))
        return self.cursor.fetchall()
