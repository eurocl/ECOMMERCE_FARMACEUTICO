"""
=========================================
MAIN.PY
-----------------------------------------
Programa principal del Ecommerce
Farmacéutico.
=========================================
"""

from database import crear_base_datos

from crud import (
    agregar_producto,
    consultar_productos,
    buscar_nombre,
    buscar_categoria,
    modificar_producto,
    eliminar_producto
)


def menu():

    while True:

        print("\n" + "=" * 50)
        print("      ECOMMERCE FARMACÉUTICO")
        print("=" * 50)

        print("1 - Registrar producto")
        print("2 - Mostrar productos")
        print("3 - Buscar por nombre")
        print("4 - Buscar por categoría")
        print("5 - Modificar producto")
        print("6 - Eliminar producto")
        print("7 - Salir")

        opcion = input("\nSeleccione una opción: ")

        match opcion:

            case "1":
                agregar_producto()

            case "2":
                consultar_productos()

            case "3":
                buscar_nombre()

            case "4":
                buscar_categoria()

            case "5":
                modificar_producto()

            case "6":
                eliminar_producto()

            case "7":
                print("\nGracias por utilizar el sistema.")
                break

            case _:
                print("\nOpción inválida. Intente nuevamente.")


def main():

    crear_base_datos()
    menu()


if __name__ == "__main__":
    main()