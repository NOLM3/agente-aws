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


print(listar_encendidos())
