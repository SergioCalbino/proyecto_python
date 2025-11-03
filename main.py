from service.ProductService import ProductoService


class App:
    def __init__(self):
        self.service = ProductoService()

    def _input_validado(self, prompt, funcion_validacion, mensaje_error):
        while True:
            valor = input(prompt).strip()
            if funcion_validacion(valor):
                return valor
            else:
                print(mensaje_error)

    def mostrar_menu(self):

        print("Menu de productos")
        print("1 - Registrar Producto")
        print("2 - Listar Producto")
        print("3 - Buscar Producto por Id")
        print("4 - Editar Producto ")
        print("5 - Eliminar Producto ")



        return input("Seleccione una opcion: ")


    def registar_producto(self):
        print("Ingrese los datos para registar un nuevo producto ")

        nombre = self._input_validado(
            prompt="Nombre: ",
            mensaje_error="El nombre es obligatorio. Intente de nuevo. ",
            funcion_validacion=lambda val: bool(val)

        )
        descripcion = input("Ingrese la descripcion: ").strip()
        cantidad = self._input_validado(
            prompt="Cantidad: ",
            mensaje_error="La cantidad debe ser un numero entero no negativo. Intente de nuevo. ",
            funcion_validacion=lambda val: val.isdigit()
        )
        precio = self._input_validado(
            prompt="Precio: ",
            mensaje_error="El precio debe ser un numero positivo mayor que cero. Intente de nuevo. ",
            funcion_validacion= lambda val: val.replace('.', '', 1).isdigit() and float (val) > 0
        )
        categoria= self._input_validado(
            prompt="Categoria: ",
            mensaje_error="La categoria es obligatoria. Intente de nuevo. ",
            funcion_validacion= lambda val: bool(val)
        )
        self.service.crear_producto(nombre, descripcion, cantidad, precio, categoria)


    def listar_productos(self):
       productos = self.service.obtener_todos_los_productos()
       if not productos:
           print("No hay productos para mostrar. ")
           return
       for producto in productos:
           print(producto)

    def buscar_un_producto(self):
        producto_id = self._input_validado(
            prompt="Producto id: ",
            mensaje_error= "El id del producto debe ser un numero entero positivo. Intente de nuevo. ",
            funcion_validacion= lambda val: val.isdigit()
        )
        producto_a_buscar = self.service.obtener_producto_por_id(producto_id)
        if not producto_a_buscar:
            print("No se ha encontrado un prodcuto con ese id. ")
            return
        print(producto_a_buscar)

    def editar_producto(self):
        producto_id = self._input_validado(
            prompt="Producto id: ",
            mensaje_error="El id del producto debe ser un numero entero positivo. Intente de nuevo. ",
            funcion_validacion=lambda val: val.isdigit()
        )
        producto_actual = self.service.obtener_producto_por_id(producto_id)

        if not producto_actual:
            print("No se ha encontrado un prodcuto con ese id. ")
            return

        print("Se va a editar el siguiente producto: ")
        print(f"\nEditando el producto: {producto_actual[1]} (Categoría: {producto_actual[5]})")

        nombre = self._input_validado(
            prompt="Nombre: ",
            mensaje_error="El nombre es obligatorio. Intente de nuevo. ",
            funcion_validacion=lambda val: bool(val)

        )
        descripcion = input("Ingrese la descripcion: ").strip()
        cantidad = self._input_validado(
            prompt="Cantidad: ",
            mensaje_error="La cantidad debe ser un numero entero no negativo. Intente de nuevo. ",
            funcion_validacion=lambda val: val.isdigit()
        )
        precio = self._input_validado(
            prompt="Precio: ",
            mensaje_error="El precio debe ser un numero positivo mayor que cero. Intente de nuevo. ",
            funcion_validacion=lambda val: val.replace('.', '', 1).isdigit() and float(val) > 0
        )
        categoria = self._input_validado(
            prompt="Categoria: ",
            mensaje_error="La categoria es obligatoria. Intente de nuevo. ",
            funcion_validacion=lambda val: bool(val)
        )

        datos_nuevos = {}
        if nombre:
            datos_nuevos["nombre"] = nombre
        if descripcion:
            datos_nuevos["descripcion"] = descripcion
        if cantidad:
            datos_nuevos["cantidad"] = int(cantidad)
        if precio:
            datos_nuevos["precio"] = float(precio)
        if categoria:
            datos_nuevos["categoria"] = categoria

        producto_a_editar = self.service.actualizar_producto(producto_id, datos_nuevos)
        print(producto_a_editar)


    def eliminar_producto(self):
        producto_id = self._input_validado(
            prompt="Producto id: ",
            mensaje_error="El id del producto debe ser un numero entero positivo. Intente de nuevo. ",
            funcion_validacion=lambda val: val.isdigit()
        )
        producto_actual = self.service.obtener_producto_por_id(producto_id)
        if not producto_actual:
            print("No se ha encontrado un prodcuto con ese id. ")
            return
        self.service.eliminar_producto(producto_id)
        print(f"Producto con id {producto_id} eliminado con exito. ")







    def run(self):
        while True:

            opcion = self.mostrar_menu()

            if opcion == "1":
                self.registar_producto()

            elif opcion == "2":
                self.listar_productos()

            elif opcion == "3":
                self.buscar_un_producto()

            elif opcion == "4":
                self.editar_producto()

            elif opcion == "5":
                self.eliminar_producto()

            else: print("Opcion no valida ")

            input(f"Presione Enter para continuar...")

if __name__ == "__main__":
    app = App()
    app.run()
