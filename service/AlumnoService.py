from entities.Alumno import Alumno
from repository.AlumnoRepository import AlumnoRepository



class AlumnoService:
    def __init__(self):
        self.repository = AlumnoRepository()


    def crear_alumno(self, nombre, apellido, edad, curso, email):

        if not nombre:
            print("El nombre es obligatorio. Por favor, ingrese todos los datos. ")
            return None
        if not apellido:
            print("El apellido es obligatorio. Por favor, ingrese todos los datos. ")
            return None
        if not edad:
            print("La edad es obligatoria. Por favor, ingrese todos los datos. ")
            return None
        if not curso:
            print("El curso es obligatorio. Por favor, ingrese todos los datos. ")
            return None
        try:
            edad_num = int(edad)
            if not (5 <= edad_num <= 120):
                print("La edad debe estar entre 5 y 120 años. Por favor, ingrese una edad válida. ")
                return None
        except ValueError:
            print("La edad debe ser un número entero. Por favor, ingrese una edad válida. ")
            return None

        if not '@' in email:
            print("Email no valido")
            return None




        nuevo_alumno = Alumno(nombre, apellido, edad, curso, email)
        self.repository.save(nuevo_alumno)
        print("¡Alumno creado con éxito!")
        return None





