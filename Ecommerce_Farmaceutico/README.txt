# Ecommerce Farmacéutico (CLI - Python)

Este proyecto es un sistema de gestión de productos para un ecommerce farmacéutico desarrollado en Python.  
Permite administrar medicamentos mediante consola utilizando una base de datos SQLite.

---

##Funcionalidades

El sistema permite:

- Registrar productos (CREATE)
- Mostrar todos los productos (READ)
- Buscar productos por nombre
- Buscar productos por categoría
- Modificar productos (UPDATE)
- Eliminar productos (DELETE)

---

## Tecnologías utilizadas

- Python 3
- SQLite3
- Programación estructurada
- Consola (CLI)

---

## Estructura del proyecto
Ecommerce_Farmaceutico/
│
├── main.py # Menú principal del sistema
├── crud.py # Funciones CRUD (operaciones con productos)
├── database.py # Conexión y creación de base de datos
├── farmacia.db # Base de datos SQLite (se genera automáticamente)


---



---

## Cómo ejecutar el proyecto

1. Abrir una terminal en la carpeta del proyecto
2. Ejecutar el siguiente comando:

```bash
python main.py