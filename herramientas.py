import json


def cargar_recursos():
    archivo = open("recursos.json")
    recursos = json.load(archivo)
    archivo.close()
    return recursos


def listar_encendidos():
    encendidos = []
    for recurso in cargar_recursos():
        if recurso["estado"] == "encendido":
            encendidos.append(recurso)
    return encendidos


def listar_apagados():
    apagados = []
    for recurso in cargar_recursos():
        if recurso["estado"] == "apagado":
            apagados.append(recurso)
    return apagados


def calcular_costo():
    por_hora = 0
    for recurso in listar_encendidos():
        por_hora = por_hora + recurso["precio_hora"]
    por_mes = por_hora * 730
    return {"por_hora": round(por_hora, 2), "por_mes": round(por_mes, 2)}


if __name__ == "__main__":
    print(listar_encendidos())
    print(calcular_costo())
