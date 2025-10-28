

class Alumno():
    def __init__(self, nombre, apellido, edad, curso, email, id=None):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.curso = curso
        self.email = email

    def __str__(self):
        return f"ID: {self.id}, Nombre {self.nombre}, apellido {self.apellido }, edad {self.edad}, curso { self.curso}, email {self.email }"



