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

## Ejercicio MCP: Claude Code + SQLite

La misma pregunta, pero sin escribir el agente: Claude Code consulta los datos con SQL a través de un servidor MCP (`mcp-sqlite`). La base está abierta en solo lectura.

### Archivos

- `.mcp.json`: le dice a Claude Code cómo conectarse a la base de datos.
- `ejercicio-mcp/recursos.db`: la base de datos SQLite, con los mismos datos de `recursos.json`.
- `ejercicio-mcp/crear_db.py`: crea `recursos.db` a partir de `recursos.json`.
- `ejercicio-mcp/pruebas.py`: le hace 10 preguntas a Claude y compara cada respuesta con la correcta.

### Cómo usarlo

Necesitas [Claude Code](https://claude.com/claude-code) y [uv](https://docs.astral.sh/uv/). Ejecuta todo desde la carpeta `agente-aws`.

1. Abre Claude Code y acepta el servidor MCP `sqlite` cuando te lo pida:
   ```
   claude
   ```
2. Pregunta, por ejemplo: "¿qué recursos tengo encendidos y cuánto cuestan?"

Para ejecutar las pruebas (usan tu cuenta de Claude):
```
python3 ejercicio-mcp/pruebas.py
```

Si cambias `recursos.json`, vuelve a crear la base:
```
rm ejercicio-mcp/recursos.db
python3 ejercicio-mcp/crear_db.py
```
Las respuestas correctas de `pruebas.py` están escritas a mano: si cambian los datos, actualízalas también.
