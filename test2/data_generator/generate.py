import os
import time
import random
import oracledb

ORACLE_HOST = os.getenv("ORACLE_HOST", "localhost")
ORACLE_PORT = os.getenv("ORACLE_PORT", "1521")
ORACLE_SERVICE = os.getenv("ORACLE_SERVICE", "XEPBD1")
ORACLE_USER = os.getenv("ORACLE_USER", "appuser")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "apppass")

def get_connection():
    return oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        host=ORACLE_HOST,
        port=ORACLE_PORT,
        service_name=ORACLE_SERVICE
    )

while True:
    try:
        conn = get_connection()
        cur = conn.cursor()
        value = random.randint(0, 100)
        cur.execute("INSERT INTO sensor_data (value) VALUES (:1)", [value])
        conn.commit()
        print(f"[GENERATOR] Inserted value: {value}")
        cur.close()
        conn.close()
    except Exception as e:
        print("[ERROR]", e)
    time.sleep(5)

