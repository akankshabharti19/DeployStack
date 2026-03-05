import mysql.connector
import os

import time

def get_connection(retries=5, delay=2):
    for i in range(retries):
        try:
            return mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME")
            )
        except:
            time.sleep(delay)
    raise Exception("Database not reachable after retries")