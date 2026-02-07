from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)




def init_db():
    conn = sqlite3.connect("scores.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS scores(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


init_db()



@app.route('/')
def home():
    return render_template('index.html')


@app.route('/quiz')
def quiz():
    return render_template('quiz.html')


@app.route('/result')
def result():
    return render_template('result.html')


@app.route('/leaderboard')
def leaderboard():

    conn = sqlite3.connect("scores.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT name, score, date
        FROM scores
        ORDER BY score DESC
        LIMIT 10
    """)

    scores = cur.fetchall()
    conn.close()

    return render_template('leaderboard.html', scores=scores)



@app.route('/save_score', methods=['POST'])
def save_score():

    data = request.get_json()

    name = data['name']
    score = data['score']
    total = data['total']

    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    conn = sqlite3.connect("scores.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO scores(name, score, total, date) VALUES (?,?,?,?)",
        (name, score, total, date)
    )

    conn.commit()
    conn.close()

    return jsonify({"status": "success"})



if __name__ == "__main__":
    app.run(debug=True)
