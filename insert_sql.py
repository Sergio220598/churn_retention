import pandas as pd
import sqlite3

# Cargar CSV
df = pd.read_csv("dataset_churn_simulado.csv")

# Conectar a SQLite (crea archivo churn.db si no existe)
conn = sqlite3.connect("churn_simulado.db")

# Insertar en tabla
df.to_sql("churn", conn, if_exists="replace", index=False)

conn.close()
