from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

db = 'database.db'

def conexion_db():
    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    return conn

def crear_tabla():
    conn = conexion_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            qualification TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    ''')
    conn.commit()
    conn.close()

crear_tabla()

#creacion de rutas para la API REST

@app.route('/users', methods=['GET'])
def obtener_usuarios():
    conn = conexion_db()
    cursor = conn.cursor()
    users = cursor.execute('SELECT * FROM users').fetchall()
    conn.close()
    return jsonify([dict(user) for user in users])

@app.route('/users', methods=['POST'])
def agregar_usuario():
    data = request.get_json()
    name = data.get('name')
    qualification = data.get('qualification')
    email = data.get('email')

    insertar_usuari(name, qualification, email)

    return jsonify({'message': 'User added successfully'}), 201

def insertar_usuari(name, qualification, email):
    conn = conexion_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (name, qualification, email)
        VALUES (?, ?, ?)
    ''', (name, qualification, email))
    conn.commit()
    conn.close()


if __name__ == '__main__':
    app.run(debug=True)