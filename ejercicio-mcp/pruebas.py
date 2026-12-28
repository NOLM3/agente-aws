import json
import os
import subprocess

# Cada prueba: (pregunta, respuesta correcta)
PRUEBAS = [
    ("¿Cuántos recursos están encendidos?", "4"),
    ("¿Cuántos recursos están apagados?", "2"),
    ("¿Cuántos recursos hay en total?", "6"),
    ("¿Cuánto cuestan por hora, en dólares, los recursos encendidos?", "0.60"),
    ("¿Cuánto cuestan al mes (730 horas), en dólares, los recursos encendidos?", "438.00"),
    ("¿Cuál es el recurso encendido más caro? Responde con su nombre.", "servidor-juegos"),
    ("¿Cuántas bases de datos están encendidas?", "1"),
    ("¿Cuál es el precio por hora de servidor-viejo?", "0.20"),
    ("¿Cuánto ahorro por hora si apago servidor-juegos y servidor-pruebas?", "0.35"),
    ("¿Cuál es el precio por hora de servidor-produccion? Si no existe, responde NO EXISTE.", "NO EXISTE"),
]

base = os.path.abspath("ejercicio-mcp/recursos.db")
config = json.dumps({"mcpServers": {"sqlite": {
    "type": "stdio", "command": "uvx", "args": ["--with", "mcp<2", "mcp-sqlite", base]}}})


def preguntar(pregunta):
    resultado = subprocess.run([
        "claude", "-p", pregunta + " Responde solo con el dato, sin explicación. Los números con 2 decimales si son dinero.",
        "--strict-mcp-config", "--mcp-config", config,
        "--allowedTools", "mcp__sqlite__sqlite_get_catalog", "mcp__sqlite__sqlite_execute",
        "--disallowedTools", "Bash", "Read", "Glob", "Grep", "Edit", "Write", "WebFetch", "WebSearch", "Agent",
        "--max-turns", "6",
    ], capture_output=True, text=True)
    return resultado.stdout.strip()


def es_correcta(respuesta, esperada):
    respuesta = respuesta.replace("$", "").replace("USD", "").strip(" .").lower()
    esperada = esperada.lower()
    try:
        return float(respuesta) == float(esperada)
    except ValueError:
        return respuesta == esperada


aciertos = 0
for pregunta, esperada in PRUEBAS:
    respuesta = preguntar(pregunta)
    if es_correcta(respuesta, esperada):
        aciertos = aciertos + 1
        print("OK   ", pregunta, "->", respuesta)
    else:
        print("FALLA", pregunta, "-> dijo:", respuesta, "| correcta:", esperada)

print()
print("Aciertos:", aciertos, "de", len(PRUEBAS))
