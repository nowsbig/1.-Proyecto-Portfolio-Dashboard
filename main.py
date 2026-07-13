from config import Cuentas, Activo, Portafolio


def ejecutar_dashboard():
    mi_portafolio = Portafolio()
    
    btc = Activo("BTC", 0.015)
    mi_portafolio.agregar_activo(btc)
    
    precios = {"BTC": 80000}

    valor_total = mi_portafolio.calcular_valor_total(precios)
    print(f"El valor total es: {valor_total} EUR")

if __name__ == "__main__":
    ejecutar_dashboard()    