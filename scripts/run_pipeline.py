import psycopg2
import logging
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/pipeline.log"),
        logging.StreamHandler()
    ],
    force=True
)

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

def run_sql_file(cursor, filepath):
    with open(filepath, "r") as file:
        cursor.execute(file.read())

def main():
    logging.info("Pipeline started")

    conn = get_connection()
    cur = conn.cursor()

    run_sql_file(cur, "sql/transform_sales.sql")

    conn.commit()
    cur.close()
    conn.close()

    logging.info("Pipeline finished successfully")

if __name__ == "__main__":
    main()
