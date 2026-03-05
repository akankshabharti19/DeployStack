from flask import Flask
from db import get_connection
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [DeployStack] %(message)s"
)

app = Flask(__name__)

@app.route("/")
def home():
    app.logger.info("Home endpoint accessed")
    return "DeployStack Running"

@app.route("/health")
def health():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        conn.close()
        app.logger.info("Health check passed")
        return {"status": "healthy"}
    except Exception as e:
        app.logger.error(f"Health check failed: {e}")
        return {"status": "db unreachable"}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
