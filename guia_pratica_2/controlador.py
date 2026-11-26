from modelo import ListaAlquiler
from vista import VistaAlquiler

class ControladorAlquiler:
    def __init__(self, modelo, vista):
        self.modelo = ListaAlquiler() 
        self.vista = VistaAlquiler()  

    def ejecutar(self):
        while True:
            self.vista.menu()
            opcion = self.vista.pedir_opcion()
            if opcion == "1":
                codigo, tipo, tarifa_hora, disponibles = self.vista.pedir_datos_tipo_bicicleta()
                self.registrar_tipo_bicicleta(codigo, tipo, tarifa_hora, disponibles)
                self.vista.mostrar_mensaje("Tipo de bicicleta registrado exitosamente.")
            elif opcion == "8":
                self.guardar_archivos()
                print("Archivos guardados. Saliendo...")
                break
            else:
                print("Opción inválida. Intente nuevamente.")