import psycopg2
import time
import os
from datetime import datetime

# Lee la dirección desde el entorno (Docker) o usa localhost por defecto
DB_HOST = os.environ.get("DB_HOST", "db_industrial")

config = {
    "host": DB_HOST,
    "database": "fabrica_db",
    "user": "postgres",
    "password": "mi_password",
    "port": "5432"
}

def conectar_y_crear_tabla():
    while True:
        try:
            conn = psycopg2.connect(**config)
            cur = conn.cursor()
            # Creamos la tabla si no existe
            cur.execute("""
                CREATE TABLE IF NOT EXISTS produccion (
                    id SERIAL PRIMARY KEY,
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    maquina VARCHAR(50),
                    piezas_buenas INT
                );
            """)
            conn.commit()
            cur.close()
            return conn
        except Exception as e:
            print(f"[{datetime.now()}] Esperando conexión... (Error: {e})")
            time.sleep(5)

def enviar_datos():
    conn = conectar_y_crear_tabla()
    print("¡Conexión establecida y tabla verificada!")
    
    try:
        while True:
            cur = conn.cursor()
            cur.execute("INSERT INTO produccion (maquina, piezas_buenas) VALUES (%s, %s)", 
                        ("Inyectora_01", 100))
            conn.commit()
            print(f"[{datetime.now()}] Dato insertado correctamente.")
            cur.close()
            time.sleep(10) # Envía un dato cada 10 segundos
    except Exception as e:
        print(f"Error durante la inserción: {e}")
        conn.close()

if __name__ == "__main__":
    enviar_datos()