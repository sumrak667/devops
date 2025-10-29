from flask import Flask
import mysql.connector

print("Feature DB branch running")

app = Flask(__name__)

@app.route('/')
def index():
    db = mysql.connector.connect(
        host="192.168.104.4", 
        user="flaskuser",
        password="flaskpass",
        database="devops_lab"
    )
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user")
    rows = cursor.fetchall()
    html = "<h2>Users from Database:</h2><ul>"
    for row in rows:
        html += f"<li>ID: {row[0]} | Name: {row[1]} | Role: {row[2]}</li>"
    html += "</ul>"
    db.close()
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
