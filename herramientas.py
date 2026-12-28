import json


def cargar_recursos():
    archivo = open("recursos.json")
    recursos = json.load(archivo)
    archivo.close()
    return recursos


print(cargar_recursos())
