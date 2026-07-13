# config.py
class Cuentas:
    def __init__(self, nombre):
        self.nombre = nombre

class Activo:
    def __init__(self, moneda, cantidad):
        self.moneda = moneda
        self.cantidad = cantidad

class Portafolio:
    def __init__(self):
        # Esta lista es el "depósito" donde guardaremos nuestros objetos Activo
        self.activos = []

    def agregar_activo(self, activo):
        self.activos.append(activo)

    def calcular_valor_total(self, precios_mercado):
        total = 0.0
        for activo in self.activos:
            try:
                moneda = activo.moneda.upper()
                total += activo.cantidad * precios_mercado[moneda]
            except KeyError:
                print(f"Advertencia: No se encontró precio para {activo.moneda}. Saltando")
        return total