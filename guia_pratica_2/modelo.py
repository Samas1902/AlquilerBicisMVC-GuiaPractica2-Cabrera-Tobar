class TipoBicicleta:
    def __init__(self, codigo, tipo, tarifa_hora, disponibles):
        self.codigo = codigo
        self.tipo = tipo
        self.tarifa_hora = tarifa_hora
        self.disponibles = disponibles

        #bicicleta.txt

    def __str__(self):
        return f"Tipo: {self.tipo}, Marca: {self.marca}, Modelo: {self.modelo}"

class Alquiler:
    def __init__(self, numero, codigo_tipo, cantidad, horas, total, fecha, estado):
        self.numero = numero
        self.codigo_tipo = codigo_tipo
        self.cantidad = cantidad
        self.horas = horas
        self.total = total
        self.fecha = fecha
        self.estado = estado
        self.cargar_archivos()  # cargar cuando inicia

        #alquileres.txt

    def __str__(self):
        return f"Número: {self.numero}, Código Tipo: {self.codigo_tipo}, Cantidad: {self.cantidad}, Horas: {self.horas}, Total: {self.total}, Fecha: {self.fecha}, Estado: {self.estado}"

class ListaAlquiler:
    def __init__(self, ruta_bicicletas = "bicicletas.txt", ruta_alquileres = "alquileres.txt"):
        self.alquileres = []
        self.tipos_bicicletas = []
        self.ruta_bicicletas = ruta_bicicletas
        self.ruta_alquileres = ruta_alquileres
        self.cargar_archivos()  # cargar cuando inicia

    def registrar_tipo_bicicleta(self, codigo, tipo, tarifa_hora, disponibles):
        tipo_bicicleta = TipoBicicleta(codigo, tipo, tarifa_hora, disponibles)
        self.tipos_bicicletas.append(tipo_bicicleta)
        return tipo_bicicleta
        
    def cargar_archivos(self):
        pass

    def guardar_archivos(self):
        pass