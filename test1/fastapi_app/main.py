from fastapi import FastAPI
import oracledb
import os
from apscheduler.schedulers.background import BackgroundScheduler

app = FastAPI()

# Database config
ORACLE_HOST = os.getenv("ORACLE_HOST", "localhost")
ORACLE_PORT = os.getenv("ORACLE_PORT", "1521")
ORACLE_SERVICE = os.getenv("ORACLE_SERVICE", "XE")
ORACLE_USER = os.getenv("ORACLE_USER", "appuser")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "apppass")

# Connect to Oracle
def get_connection():
    return oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        host=ORACLE_HOST,
        port=ORACLE_PORT,
        service_name=ORACLE_SERVICE
    )

# Function to run periodically
def fetch_data():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 'Hello from Oracle DB' FROM dual")
        result = cursor.fetchone()
        print("[SCHEDULER] Query Result:", result)
        cursor.close()
        conn.close()
    except Exception as e:
        print("[ERROR]", e)

# Scheduler setup
scheduler = BackgroundScheduler()
scheduler.add_job(fetch_data, "interval", seconds=30)
scheduler.start()

@app.get("/")
def root():
    return {"message": "FastAPI connected to Oracle!"}

@app.get("/query")
def run_query():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 'Manual query OK' FROM dual")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}

