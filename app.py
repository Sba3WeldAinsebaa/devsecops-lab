from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Secrets FICTIFS, volontairement exposés pour le lab
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
DB_PASSWORD = "SuperSecret123!"

@app.route("/")
def index():
    return "Application de test - vulnerable-webapp"

@app.route("/user")
def user():
    # Faille volontaire : injection SQL (détectable par Semgrep)
    name = request.args.get("name", "")
    conn = sqlite3.connect(":memory:")
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return str(conn.execute(query).fetchall())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
Tout en bas, dans Commit message, tu peux laisser le texte par défaut.
Clique sur Commit changes.



