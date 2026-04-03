import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_session import Session
import bcrypt

app = Flask(__name__)
app.config["SECRET_KEY"] = "super_secret_antigravity_key_123!"
app.config["SESSION_TYPE"] = "filesystem"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_USE_SIGNER"] = True
Session(app)

DB_FILE = 'database.sqlite'

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            password BLOB NOT NULL,
            created_at TIMESTAMP NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            priority TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0,
            created_at TIMESTAMP NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    conn.close()

# Initialize DB on start
init_db()

def login_required(f):
    def wrap(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    wrap.__name__ = f.__name__
    return wrap

@app.route("/")
def index():
    return redirect(url_for('login'))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and bcrypt.checkpw(password.encode('utf-8'), user["password"]):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            flash("Login successful! Welcome aboard.", "success")
            return redirect(url_for("todo"))
        else:
            flash("Invalid credentials. Mission aborted.", "error")
            
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        
        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("register"))
            
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        
        if user:
            conn.close()
            flash("Username already taken.", "error")
            return redirect(url_for("register"))
            
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        
        conn.execute('INSERT INTO users (username, email, password, created_at) VALUES (?, ?, ?, ?)',
                     (username, email, hashed_password, datetime.utcnow()))
        conn.commit()
        conn.close()
        
        flash("Registration successful. You may now ignite engines and login.", "success")
        return redirect(url_for("login"))
        
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out. See you space cowboy.", "success")
    return redirect(url_for("login"))

@app.route("/todo")
@login_required
def todo():
    user_id = session.get("user_id")
    username = session.get("username")
    
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM todos WHERE user_id = ? ORDER BY created_at DESC', (user_id,)).fetchall()
    conn.close()
    
    # Adapt the sqlite rows to match template expectations
    task_list = []
    total = len(tasks)
    completed = 0
    
    for t in tasks:
        item = dict(t)
        item["_id"] = item["id"]  # Match existing template MongoDB syntax mappings
        if item["completed"]:
            completed += 1
        task_list.append(item)
        
    pending = total - completed
    
    return render_template("todo.html", 
                         username=username, 
                         tasks=task_list, 
                         total=total, 
                         completed_count=completed, 
                         pending_count=pending)

@app.route("/todo/add", methods=["POST"])
@login_required
def add_todo():
    text = request.form.get("text")
    priority = request.form.get("priority", "Low")
    
    if text:
        conn = get_db_connection()
        conn.execute('INSERT INTO todos (user_id, text, priority, completed, created_at) VALUES (?, ?, ?, ?, ?)',
                     (session.get("user_id"), text, priority, False, datetime.utcnow()))
        conn.commit()
        conn.close()
        flash("Mission added to log.", "success")
    else:
        flash("Task cannot be empty.", "error")
        
    return redirect(url_for("todo"))

@app.route("/todo/complete/<task_id>", methods=["POST"])
@login_required
def complete_todo(task_id):
    conn = get_db_connection()
    task = conn.execute('SELECT completed FROM todos WHERE id = ? AND user_id = ?', (task_id, session.get("user_id"))).fetchone()
    if task:
        new_status = not task["completed"]
        conn.execute('UPDATE todos SET completed = ? WHERE id = ?', (new_status, task_id))
        conn.commit()
        if new_status:
            flash("Mission accomplished!", "success")
    conn.close()
            
    return redirect(url_for("todo"))

@app.route("/todo/delete/<task_id>", methods=["POST"])
@login_required
def delete_todo(task_id):
    conn = get_db_connection()
    res = conn.execute('DELETE FROM todos WHERE id = ? AND user_id = ?', (task_id, session.get("user_id")))
    conn.commit()
    if res.rowcount > 0:
        flash("Mission deleted.", "success")
    conn.close()
    return redirect(url_for("todo"))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
