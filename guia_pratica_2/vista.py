class VistaAlquiler:

    def menu(self):
        while True:
            print("\n--- ALQUILER DE BICICLETAS EN EL BARRANCO ---")
            print("1. Registrar tipo de bicicleta")
            print("2. Mostrar tipos de bicicleta")
            print("3. Alquilar")
            print("4. Buscar por nombre")
            print("5. Devolver/Anular")
            print("6. Mostrar Alquileres")
            print("7. Reporte General")
            print("8. Salir (Guardar archivos)")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def pedir_opcion(self):
        return input("Seleccione una opción: ").strip()

    def pedir_datos_tipo_bicicleta(self):
        codigo = input("Ingrese el código del tipo de bicicleta: ")
        tipo = input("Ingrese el tipo de bicicleta: ")
        tarifa_hora = float(input("Ingrese la tarifa por hora: "))
        disponibles = int(input("Ingrese la cantidad disponible: "))
        return codigo, tipo, tarifa_hora, disponibles