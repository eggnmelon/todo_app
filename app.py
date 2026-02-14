from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host='YOURHOST',
        user='YOURUSER',
        password='YOURPASSWORD',
        database='YOURDB',
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks")
        tasks = cursor.fetchall()
    db.close()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    description = request.form['description']
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("INSERT INTO tasks (description) VALUES (%s)", (description,))
        db.commit()
    db.close()
    return redirect('/')

@app.route('/complete/<int:id>')
def complete(id):
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("UPDATE tasks SET completed = 1 WHERE id = %s", (id,))
        db.commit()
    db.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    db = get_db()
    with db.cursor() as cursor:
        cursor.execute("DELETE FROM tasks WHERE id = %s", (id,))
        db.commit()
    db.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
