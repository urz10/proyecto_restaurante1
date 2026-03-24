from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database/restaurante.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()

    restaurante = conn.execute('SELECT * FROM restaurante').fetchone()

    menu = conn.execute(
        "SELECT * FROM menu_almuerzo WHERE fecha = '2026-03-22'"
    ).fetchall()

    conn.close()

    return render_template('index.html', restaurante=restaurante, menu=menu)

if __name__ == '__main__':
    app.run(debug=True)