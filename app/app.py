from flask import Flask
from db import get_connection

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask 2-Tier App Running"

@app.route("/health")
def health():
    try:
        conn = get_connection()
        conn.close()
        return {"status": "healthy"}
    except Exception as e:
        return {"status": "db unreachable"}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
