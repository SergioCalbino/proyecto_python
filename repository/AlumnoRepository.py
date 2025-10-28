import sqlite3
from entities import Alumno

class AlumnoRepository():
    def __init__(self, db_name='gestion.db'):
        self.connection = sqlite3.Connection(db_name)
        self.cursor = self.connection.cursor()
        self._crear_tabla()

    def _crear_tabla(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS alumnos
        ( id INTEGER PRIMARY KEY AUTOINCREMENT,
          nombre TEXT NOT NULL,
          apellido TEXT NOT NULL,
          edad INTEGER CHECK(edad >= 5 AND edad <= 120),
          curso TEXT NOT NULL,
          email TEXT UNIQUE CHECK (email LIKE '%@%')
        )""")

    def find_all(self):
        self.cursor.execute("""SELECT * FROM alumnos""")
        return self.cursor.fetchall()

    def find_by_id(self, alumno_id):
        self.cursor.execute("""SELECT * FROM alumnos WHERE id = ?""", (alumno_id))
        return self.cursor.fetchone()

    def save(self, alumno: Alumno):
        alumno_data = (alumno.nombre, alumno.apellido, alumno.edad, alumno.curso, alumno.email)
        self.cursor.execute("""INSERT INTO alumnos (nombre, apellido, edad, curso, email)
        VALUES (?,?,?,?,?)""", alumno_data)
        self.connection.commit()

    def update(self, alumno: Alumno):
        alumno_data = (alumno.nombre, alumno.apellido, alumno.edad, alumno.curso, alumno.email, alumno.id)
        self.cursor.execute("""UPDATE alumnos SET nombre = ?, apellido = ?, edad = ?, curso = ?, email = ?
        WHERE id = ?""", alumno_data)
        self.connection.commit()
        return self.cursor.rowcount

    def delete(self, alumno_id):
        self.cursor.execute("""DELETE FROM alumnos WHERE id = ?""", (alumno_id,))
        self.connection.commit()
        return self.cursor.rowcount

    def close(self):
        self.connection.close()





