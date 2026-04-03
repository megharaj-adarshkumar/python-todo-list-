import sqlite3

def show_database():
    conn = sqlite3.connect('database.sqlite')
    
    print("--- USERS TABLE ---")
    users = conn.execute('SELECT id, username, email, created_at FROM users').fetchall()
    if not users:
        print("No users found.")
    for u in users:
        print(f"ID: {u[0]} | Username: {u[1]} | Email: {u[2]} | Created: {u[3]}")
        
    print("\n--- TODOS TABLE ---")
    todos = conn.execute('SELECT id, user_id, text, priority, completed FROM todos').fetchall()
    if not todos:
        print("No tasks found.")
    for t in todos:
        status = "Done" if t[4] else "Pending"
        print(f"Task ID: {t[0]} | User ID: {t[1]} | Priority: {t[3]} | Status: {status} | Text: {t[2]}")
        
    conn.close()

if __name__ == '__main__':
    show_database()
