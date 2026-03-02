import mysql.connector
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Connect to MySQL without specifying a database
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Aman@567",
    "port": 3306
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    
    # Create the cutoff_db database
    logger.info("Creating cutoff_db database...")
    cursor.execute("CREATE DATABASE IF NOT EXISTS cutoff_db")
    logger.info("✅ cutoff_db database created successfully!")
    
    cursor.close()
    conn.close()
    
except mysql.connector.Error as err:
    logger.error(f"❌ Database error: {err}")
except Exception as e:
    logger.error(f"❌ Error: {e}")
