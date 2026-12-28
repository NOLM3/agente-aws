import json
import sqlite3

recursos = json.load(open("recursos.json"))

conexion = sqlite3.connect("ejercicio-mcp/recursos.db")
conexion.execute("CREATE TABLE recursos (nombre TEXT, tipo TEXT, estado TEXT, precio_hora REAL)")
for r in recursos:
    conexion.execute(
        "INSERT INTO recursos VALUES (?, ?, ?, ?)",
        (r["nombre"], r["tipo"], r["estado"], r["precio_hora"]),
    )
conexion.commit()
conexion.close()
