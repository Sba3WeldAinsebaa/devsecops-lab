from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Secrets FICTIFS, volontairement exposés pour le lab
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
DB_PASSWORD = "SuperSecret123!"

def get_db():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, role TEXT)")
    conn.execute("INSERT INTO users (name, role) VALUES ('admin', 'administrator'), ('alice', 'user')")
    return conn

@app.route("/")
def index():
    return "Application de test - vulnerable-webapp"

@app.route("/user")
def user():
    # Faille volontaire : injection SQL (détectable par Semgrep)
    name = request.args.get("name", "")
    conn = get_db()
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return str(conn.execute(query).fetchall())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
