import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",                 # try with root first
        password="Aman@567",  # paste exactly the one you type in CLI
        database="cutoff_db",
        port=3307
    )
    print("✅ Connected successfully")
    conn.close()
except Exception as e:
    print("❌ Error:", e)
