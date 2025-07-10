import sqlite3

# Connessione al database
conn = sqlite3.connect("algo_wiki.db")
cursor = conn.cursor()

# Elimina le righe con id 9 e 10
cursor.execute("DELETE FROM algorithms WHERE id = 17")
cursor.execute("DELETE FROM algorithm_category WHERE algorithm_id = 17")
cursor.execute("DELETE FROM implementations WHERE algorithm_id = 17")

# Salva le modifiche
conn.commit()

# Chiudi la connessione
conn.close()

print("Righe con id 2 eliminate.")
