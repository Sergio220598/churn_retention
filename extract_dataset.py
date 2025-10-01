import pandas as pd
import sqlite3

# Conectar y leer la tabla completa
conn = sqlite3.connect("churn_simulado.db")
df = pd.read_sql("SELECT * FROM churn", conn)
conn.close()

# Exportar a JSON
df.to_json("churn.json", orient="records", indent=4)
