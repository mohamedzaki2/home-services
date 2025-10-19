from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

# إنشاء قاعدة بيانات SQLite
def init_db():
    conn = sqlite3.connect('services.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS requests 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  client_name TEXT, 
                  service_type TEXT, 
                  contact TEXT, 
                  request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit_request():
    client_name = request.form['client_name']
    service_type = request.form['service_type']
    contact = request.form['contact']
    
    conn = sqlite3.connect('services.db')
    c = conn.cursor()
    c.execute("INSERT INTO requests (client_name, service_type, contact) VALUES (?, ?, ?)", 
              (client_name, service_type, contact))
    conn.commit()
    conn.close()
    
    return "تم تسجيل طلبك بنجاح!"

if __name__ == '__main__':
    init_db()
    app.run(debug=True)