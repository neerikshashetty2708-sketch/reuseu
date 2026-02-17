from flask import Flask, render_template, request, redirect,session
import sqlite3

app = Flask(__name__)

app.secret_key = "reuseu_secret_key"

def init_db():
    conn = sqlite3.connect('reuseu.db')
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE,
            password TEXT NOT NULL
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            price REAL,
            seller_id INTEGER
        )
    ''')

    conn.commit()
    conn.close()

@app.route('/')
def home():
    return "Welcome to ReUseU"

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        roll_no = request.form['roll_no']
        password = request.form['password']

        conn = sqlite3.connect('reuseu.db')
        c = conn.cursor()
        c.execute("INSERT INTO users (name, roll_no, password) VALUES (?, ?, ?)",
                  (name, roll_no, password))
        conn.commit()
        conn.close()

        return "Registration Successful!"

    return render_template('register.html')



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        roll_no = request.form['roll_no']
        password = request.form['password']

        conn = sqlite3.connect('reuseu.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE roll_no=? AND password=?", (roll_no, password))
        user = c.fetchone()
        conn.close()

        if user:
            session['user_id'] = user[0]
            return "Login Successful!"
        else:
            return "Invalid Credentials"

    return render_template('login.html')
@app.route('/add_item', methods=['GET', 'POST'])

def add_item():
    if 'user_id' not in session:
        return "Please login first!"

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        price = request.form['price']
        seller_id = session['user_id']

        conn = sqlite3.connect('reuseu.db')
        c = conn.cursor()
        c.execute(
            "INSERT INTO items (title, description, price, seller_id) VALUES (?, ?, ?, ?)",
            (title, description, price, seller_id)
        )
        conn.commit()
        conn.close()
    return redirect('/view_items')
    return render_template('add_item.html')



@app.route('/view_items')
def view_items():
    conn = sqlite3.connect('reuseu.db')
    c = conn.cursor()
    c.execute("SELECT * FROM items")
    items = c.fetchall()
    conn.close()

    return render_template('view_items.html', items=items)


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
from flask import session


