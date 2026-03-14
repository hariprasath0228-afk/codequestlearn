from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DB_PATH = 'quest.db'

# Initializing the Database within the main app for simplicity
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS heroes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            xp INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

# ROUTE: Load the Website
@app.route('/')
@app.route('/')
def home():
    return "<h1>The Server is Working!</h1>"

# ROUTE: Save New User
@app.route('/api/save_hero', methods=['POST'])
def save_hero():
    data = request.json
    name = data.get('name')
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT OR IGNORE INTO heroes (name, xp) VALUES (?, 0)", (name,))
        conn.commit()
        return jsonify({"status": "success", "message": f"Hero {name} Ready!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400
    finally:
        conn.close()

# ROUTE: Update XP
@app.route('/api/update_xp', methods=['POST'])
def update_xp():
    data = request.json
    name = data.get('name')
    new_xp = data.get('xp')
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE heroes SET xp = ? WHERE name = ?", (new_xp, name))
    conn.commit()
    conn.close()
    return jsonify({"status": "success"})

# ROUTE: Get Rankings
@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name, xp FROM heroes ORDER BY xp DESC LIMIT 5")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([{"name": r[0], "xp": r[1]} for r in rows])

if __name__ == '__main__':
    init_db()
    print("Database Initialized. Running on http://127.0.0.1:5000")
    app.run(debug=True)