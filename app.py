from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'student_portal_secret_key'

def init_db():
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS students 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  name TEXT, 
                  roll_no TEXT, 
                  department TEXT)''')
    conn.commit()
    conn.close()

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'admin123':
            session['logged_in'] = True
            return redirect('/')
        else:
            error = "Ghalat Username ya Password!"
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect('/login')

@app.route('/', methods=['GET', 'POST'])
def index():
    if 'logged_in' not in session:
        return redirect('/login')
        
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        roll_no = request.form.get('roll_no', '').strip()
        department = request.form.get('department', '').strip()
        
        if not name or not roll_no or not department:
            return "Error: Tamam fields fill karna zaroori hai!", 400
        
        conn = sqlite3.connect('students.db')
        c = conn.cursor()
        c.execute("INSERT INTO students (name, roll_no, department) VALUES (?, ?, ?)", 
                  (name, roll_no, department))
        conn.commit()
        conn.close()
        return redirect('/students')
        
    return render_template('index.html')

@app.route('/students')
def students():
    if 'logged_in' not in session:
        return redirect('/login')
        
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute("SELECT * FROM students")
    all_students = c.fetchall()
    conn.close()
    return render_template('students.html', students=all_students)

# Naya Edit Route
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    if 'logged_in' not in session:
        return redirect('/login')
        
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        roll_no = request.form.get('roll_no', '').strip()
        department = request.form.get('department', '').strip()
        
        if not name or not roll_no or not department:
            return "Error: Tamam fields fill karna zaroori hai!", 400
            
        c.execute("UPDATE students SET name=?, roll_no=?, department=? WHERE id=?", 
                  (name, roll_no, department, id))
        conn.commit()
        conn.close()
        return redirect('/students')
        
    c.execute("SELECT * FROM students WHERE id=?", (id,))
    student = c.fetchone()
    conn.close()
    return render_template('edit.html', student=student)

# Naya Delete Route
@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    if 'logged_in' not in session:
        return redirect('/login')
        
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/students')

if __name__ == '__main__':
    init_db()
    app.run(debug=False)
