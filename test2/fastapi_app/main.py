from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import oracledb
import os

app = FastAPI()

ORACLE_HOST = os.getenv("ORACLE_HOST", "localhost")
ORACLE_PORT = os.getenv("ORACLE_PORT", "1521")
ORACLE_SERVICE = os.getenv("ORACLE_SERVICE", "XEPDB1")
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

@app.get("/", response_class=HTMLResponse)
def index():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, value, created_at FROM sensor_data ORDER BY created_at DESC FETCH FIRST 10 ROWS ONLY")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    html = "<h1>Latest Sensor Data</h1><table border='1'><tr><th>ID</th><th>Value</th><th>Time</th></tr>"
    for r in rows:
        html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td></tr>"
    html += "</table>"
    html += "<script>setTimeout(()=>location.reload(), 10000);</script>"
    return html

