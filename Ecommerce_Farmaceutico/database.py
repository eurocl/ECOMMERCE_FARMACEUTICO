"""
=========================================
DATABASE.PY
-----------------------------------------
Funciones relacionadas con la base de datos
=========================================
"""

import sqlite3


def conectar():
    """
    Devuelve una conexión a la base de datos.
    """
    return sqlite3.connect("farmacia.db")


def crear_base_datos():

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nombre TEXT NOT NULL,

            categoria TEXT NOT NULL,

            precio INTEGER CHECK(precio > 0),

            stock INTEGER CHECK(stock >= 0),

            laboratorio TEXT NOT NULL,

            receta TEXT NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()