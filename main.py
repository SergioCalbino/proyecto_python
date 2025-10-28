from service.AlumnoService import AlumnoService


class App:
    def __init__(self):
        self.service = AlumnoService()

    def mostrar_menu(self):

        print("Menu de alumnos")
        print("1 - Registrar Alumno")
        print("2 - Editar Alumno")
        return input("Seleccione una opcion: ")


    def registar_alumno(self):
        print("Ingrese los datos para registar el alumno")
        try:
            nombre = input("Ingrese nombre: ").strip()
            apellido = input("Ingrese apellido: ").strip()
            edad = int(input("Ingrese edad: "))
            curso = input("Ingrese curso: ").strip()
            email= input("Ingrese email: ").strip()
            self.service.crear_alumno(nombre, apellido, edad, curso, email)


        except Exception as e:
            print(f"Ocurrio un error inesperado {e} ")


    def run(self):
        while True:

            opcion = self.mostrar_menu()

            if opcion == "1":
                self.registar_alumno()

            elif opcion == "2":
                self.registar_alumno()
                break
            else: print("Opcion no valida ")

            input(f"Presione Enter para continuar...")

if __name__ == "__main__":
    app = App()
    app.run()
