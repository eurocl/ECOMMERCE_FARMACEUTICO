"""
=========================================
CRUD.PY
-----------------------------------------
Funciones CRUD del Ecommerce Farmacéutico
=========================================
"""

import sqlite3
from colorama import Fore, init
from database import conectar

# Inicializa Colorama
init(autoreset=True)

# Tupla con categorías válidas
CATEGORIAS = (
    "analgesico",
    "antibiotico",
    "vitaminas",
    "dermatologia",
    "higiene",
    "otros"
)


# ==================================================
# AGREGAR PRODUCTO
# ==================================================
def agregar_producto():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        print(Fore.CYAN + "\n===== REGISTRAR PRODUCTO =====")

        nombre = input("Nombre: ").strip().title()

        categoria = input("Categoría: ").strip().lower()

        if categoria not in CATEGORIAS:
            print(Fore.RED + "Categoría inválida.")
            return

        precio = input("Precio: ").strip()

        if not precio.isdigit():
            print(Fore.RED + "El precio debe ser un número.")
            return

        stock = input("Stock: ").strip()

        if not stock.isdigit():
            print(Fore.RED + "El stock debe ser un número.")
            return

        laboratorio = input("Laboratorio: ").strip().title()

        receta = input("¿Requiere receta? (SI/NO): ").strip().upper()

        if receta not in ("SI", "NO"):
            print(Fore.RED + "Debe responder SI o NO.")
            return

        cursor.execute("""
            INSERT INTO productos
            (nombre,categoria,precio,stock,laboratorio,receta)
            VALUES (?,?,?,?,?,?)
        """, (
            nombre,
            categoria,
            int(precio),
            int(stock),
            laboratorio,
            receta
        ))

        conexion.commit()

        print(Fore.GREEN + "\nProducto registrado correctamente.")

    except sqlite3.Error as e:

        print(Fore.RED + f"\nError: {e}")

    finally:

        conexion.close()


# ==================================================
# CONSULTAR PRODUCTOS
# ==================================================
def consultar_productos():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        cursor.execute("""
            SELECT
                id,
                nombre,
                categoria,
                precio,
                stock,
                laboratorio,
                receta
            FROM productos
            ORDER BY nombre
        """)

        productos = cursor.fetchall()

        if len(productos) == 0:
            print(Fore.YELLOW + "\nNo existen productos registrados.")
            return

        print(Fore.CYAN)
        print("=" * 95)
        print(
            f"{'ID':<5}"
            f"{'PRODUCTO':<25}"
            f"{'CATEGORÍA':<18}"
            f"{'PRECIO':<12}"
            f"{'STOCK':<10}"
            f"{'LABORATORIO':<18}"
            f"{'RECETA'}"
        )
        print("=" * 95)

        for producto in productos:

            print(
                f"{producto[0]:<5}"
                f"{producto[1]:<25}"
                f"{producto[2]:<18}"
                f"${producto[3]:<11}"
                f"{producto[4]:<10}"
                f"{producto[5]:<18}"
                f"{producto[6]}"
            )

        print("=" * 95)

    except sqlite3.Error as e:

        print(Fore.RED + str(e))

    finally:

        conexion.close()


# ==================================================
# BUSCAR POR NOMBRE
# ==================================================
def buscar_nombre():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        nombre = input("\nIngrese el nombre: ").strip().title()

        cursor.execute("""
            SELECT *
            FROM productos
            WHERE nombre LIKE ?
        """, (f"%{nombre}%",))

        productos = cursor.fetchall()

        if len(productos) == 0:
            print(Fore.YELLOW + "\nNo se encontraron productos.")
            return

        print(Fore.GREEN + "\nRESULTADOS\n")

        for producto in productos:

            print(producto)

    except sqlite3.Error as e:

        print(Fore.RED + str(e))

    finally:

        conexion.close()


# ==================================================
# BUSCAR POR CATEGORÍA
# ==================================================
def buscar_categoria():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        categoria = input("\nCategoría: ").strip().lower()

        cursor.execute("""
            SELECT *
            FROM productos
            WHERE categoria = ?
            ORDER BY nombre
        """, (categoria,))

        productos = cursor.fetchall()

        if len(productos) == 0:
            print(Fore.YELLOW + "\nNo hay productos en esa categoría.")
            return

        print(Fore.GREEN)

        for producto in productos:

            print(producto)

    except sqlite3.Error as e:

        print(Fore.RED + str(e))

    finally:

        conexion.close()


# ==================================================
# PRODUCTOS CON BAJO STOCK
# ==================================================
def productos_bajo_stock():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        cursor.execute("""
            SELECT *
            FROM productos
            WHERE stock <= 5
            ORDER BY stock
        """)

        productos = cursor.fetchall()

        if len(productos) == 0:
            print(Fore.GREEN + "\nNo existen productos con bajo stock.")
            return

        print(Fore.RED + "\n===== PRODUCTOS CON BAJO STOCK =====\n")

        for producto in productos:

            print(f"{producto[1]} | Stock: {producto[4]}")

    except sqlite3.Error as e:

        print(Fore.RED + str(e))

    finally:

        conexion.close()
        
        
        
        # ==================================================
# MODIFICAR PRODUCTO
# ==================================================
def modificar_producto():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        id_producto = input("\nIngrese el ID del producto a modificar: ")

        if not id_producto.isdigit():
            print("ID inválido.")
            return

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (int(id_producto),)
        )

        producto = cursor.fetchone()

        if producto is None:
            print("No existe un producto con ese ID.")
            return

        print("\nDeje el campo vacío para mantener el valor actual.\n")

        nombre = input(f"Nombre ({producto[1]}): ").strip()
        categoria = input(f"Categoría ({producto[2]}): ").strip().lower()
        precio = input(f"Precio ({producto[3]}): ").strip()
        stock = input(f"Stock ({producto[4]}): ").strip()
        laboratorio = input(f"Laboratorio ({producto[5]}): ").strip()
        receta = input(f"Receta ({producto[6]}): ").strip().upper()

        if nombre == "":
            nombre = producto[1]

        if categoria == "":
            categoria = producto[2]

        if precio == "":
            precio = producto[3]
        else:
            precio = int(precio)

        if stock == "":
            stock = producto[4]
        else:
            stock = int(stock)

        if laboratorio == "":
            laboratorio = producto[5]

        if receta == "":
            receta = producto[6]

        cursor.execute("""
            UPDATE productos
            SET nombre=?,
                categoria=?,
                precio=?,
                stock=?,
                laboratorio=?,
                receta=?
            WHERE id=?
        """, (
            nombre,
            categoria,
            precio,
            stock,
            laboratorio,
            receta,
            int(id_producto)
        ))

        conexion.commit()

        print("\nProducto actualizado correctamente.")

    except Exception as e:

        print("Error:", e)

    finally:

        conexion.close()
        
        
        
        
        # ==================================================
# ELIMINAR PRODUCTO
# ==================================================
def eliminar_producto():

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        id_producto = input("\nIngrese el ID del producto a eliminar: ")

        if not id_producto.isdigit():
            print("ID inválido.")
            return

        cursor.execute(
            "SELECT nombre FROM productos WHERE id=?",
            (int(id_producto),)
        )

        producto = cursor.fetchone()

        if producto is None:
            print("Producto inexistente.")
            return

        confirmar = input(
            f"¿Eliminar '{producto[0]}'? (S/N): "
        ).upper()

        if confirmar != "S":
            print("Operación cancelada.")
            return

        cursor.execute(
            "DELETE FROM productos WHERE id=?",
            (int(id_producto),)
        )

        conexion.commit()

        print("Producto eliminado correctamente.")

    except Exception as e:

        print("Error:", e)

    finally:

        conexion.close()