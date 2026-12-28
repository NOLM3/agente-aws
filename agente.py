from dotenv import load_dotenv
from google import genai
from google.genai import types

from herramientas import listar_encendidos, listar_apagados, calcular_costo

load_dotenv()
cliente = genai.Client()
MODELO = "gemini-3.5-flash-lite"

# 1. Le describimos las herramientas a la IA
herramientas = types.Tool(function_declarations=[
    {
        "name": "listar_encendidos",
        "description": "Devuelve los servidores y bases de datos que están encendidos.",
    },
    {
        "name": "listar_apagados",
        "description": "Devuelve los servidores y bases de datos que están apagados.",
    },
    {
        "name": "calcular_costo",
        "description": "Devuelve cuánto cuestan los recursos encendidos, por hora y por mes, en dólares.",
    },
])
config = types.GenerateContentConfig(tools=[herramientas])

funciones = {
    "listar_encendidos": listar_encendidos,
    "listar_apagados": listar_apagados,
    "calcular_costo": calcular_costo,
}


def preguntar(pregunta):
    mensajes = [types.Content(role="user", parts=[types.Part(text=pregunta)])]

    # 2. El bucle del agente
    while True:
        respuesta = cliente.models.generate_content(
            model=MODELO, contents=mensajes, config=config
        )

        # Si la IA no pide ninguna función, ya tiene la respuesta final
        if not respuesta.function_calls:
            return respuesta.text

        mensajes.append(respuesta.candidates[0].content)
        resultados = []
        for llamada in respuesta.function_calls:
            print("  [la IA eligió:", llamada.name + "]")
            resultado = funciones[llamada.name]()
            resultados.append(types.Part.from_function_response(
                name=llamada.name, response={"result": resultado}, id=llamada.id
            ))
        mensajes.append(types.Content(role="user", parts=resultados))


pregunta = input("Pregunta: ")
print(preguntar(pregunta))
