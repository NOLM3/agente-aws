# agente-aws

Agente de IA chico en Python, hecho como ejercicio para entender cómo funcionan los agentes por dentro.

Le preguntas "¿qué quedó encendido y cuánto me cuesta?" y Gemini decide qué función de Python usar para responderte. No usa AWS de verdad: los servidores y bases de datos son inventados y están en `recursos.json`.

## Archivos

- `agente.py`: el agente. Le describe las herramientas a Gemini, ejecuta la que elige y le devuelve el resultado.
- `herramientas.py`: las funciones que Gemini puede usar: `listar_encendidos()`, `listar_apagados()` y `calcular_costo()`.
- `recursos.json`: los datos inventados.

## Cómo usarlo

1. Clona el repositorio:
   ```
   gh repo clone NOLM3/agente-aws
   cd agente-aws
   ```
2. Instala las librerías en un entorno virtual:
   ```
   python3 -m venv .venv
   .venv/bin/pip install google-genai python-dotenv
   ```
3. Crea una clave gratis en https://aistudio.google.com/apikey y guárdala en un archivo `.env`:
   ```
   GEMINI_API_KEY=tu_clave
   ```
   `.env` está en `.gitignore`: nunca se sube a GitHub.
4. Ejecuta el agente:
   ```
   .venv/bin/python agente.py
   ```

Si aparece el error `503 UNAVAILABLE`, el modelo gratis está saturado: espera un poco y vuelve a intentar.
