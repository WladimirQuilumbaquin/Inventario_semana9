"""
main.py
Punto de entrada del Sistema de Gestión de Inventarios.
Implementa el menú interactivo en consola para gestionar productos.
"""

from servicios.inventario import Inventario
from modelos.producto import Producto


# ── Utilidades de entrada ─────────────────────────────────────────────────────

def leer_entero(mensaje: str) -> int:
    """
    Solicita al usuario un número entero, validando la entrada.

    Args:
        mensaje (str): Texto del prompt.

    Returns:
        int: Entero válido ingresado por el usuario.
    """
    while True:
        try:
            valor = int(input(mensaje).strip())
            return valor
        except ValueError:
            print("  ✗ Entrada inválida. Por favor ingrese un número entero.")


def leer_flotante(mensaje: str) -> float:
    """
    Solicita al usuario un número flotante positivo, validando la entrada.

    Args:
        mensaje (str): Texto del prompt.

    Returns:
        float: Flotante positivo válido ingresado por el usuario.
    """
    while True:
        try:
            valor = float(input(mensaje).strip())
            if valor <= 0:
                print("  ✗ El valor debe ser mayor que cero.")
            else:
                return valor
        except ValueError:
            print("  ✗ Entrada inválida. Por favor ingrese un número válido.")


# ── Opciones del menú ─────────────────────────────────────────────────────────

def opcion_agregar(inventario: Inventario) -> None:
    """Flujo para agregar un nuevo producto al inventario."""
    print("\n  ── AGREGAR PRODUCTO ──")
    id_prod = leer_entero("  ID del producto: ")
    nombre  = input("  Nombre del producto: ").strip()

    if not nombre:
        print("  ✗ El nombre no puede estar vacío.")
        return

    cantidad = leer_entero("  Cantidad inicial: ")
    if cantidad < 0:
        print("  ✗ La cantidad no puede ser negativa.")
        return

    precio = leer_flotante("  Precio unitario: $")
    producto = Producto(id_prod, nombre, cantidad, precio)
    inventario.agregar_producto(producto)


def opcion_eliminar(inventario: Inventario) -> None:
    """Flujo para eliminar un producto del inventario."""
    print("\n  ── ELIMINAR PRODUCTO ──")
    id_prod = leer_entero("  ID del producto a eliminar: ")
    inventario.eliminar_producto(id_prod)


def opcion_actualizar(inventario: Inventario) -> None:
    """Flujo para actualizar la cantidad o el precio de un producto."""
    print("\n  ── ACTUALIZAR PRODUCTO ──")
    id_prod = leer_entero("  ID del producto a actualizar: ")

    print("  ¿Qué desea actualizar?")
    print("    1. Cantidad")
    print("    2. Precio")
    sub_opcion = input("  Seleccione una opción: ").strip()

    if sub_opcion == "1":
        nueva_cantidad = leer_entero("  Nueva cantidad: ")
        inventario.actualizar_cantidad(id_prod, nueva_cantidad)
    elif sub_opcion == "2":
        nuevo_precio = leer_flotante("  Nuevo precio: $")
        inventario.actualizar_precio(id_prod, nuevo_precio)
    else:
        print("  ✗ Opción inválida.")


def opcion_buscar(inventario: Inventario) -> None:
    """Flujo para buscar productos por nombre (coincidencias parciales)."""
    print("\n  ── BUSCAR PRODUCTO ──")
    termino = input("  Ingrese el nombre o parte del nombre: ").strip()

    if not termino:
        print("  ✗ El término de búsqueda no puede estar vacío.")
        return

    resultados = inventario.buscar_por_nombre(termino)

    if not resultados:
        print(f"  No se encontraron productos que coincidan con '{termino}'.")
    else:
        separador = "-" * 65
        print(separador)
        print(f"  Resultados para '{termino}': {len(resultados)} encontrado(s)")
        print(separador)
        for producto in resultados:
            print(f"  {producto}")
        print(separador)


def opcion_listar(inventario: Inventario) -> None:
    """Muestra todos los productos registrados en el inventario."""
    print()
    inventario.mostrar_inventario()


# ── Menú principal ────────────────────────────────────────────────────────────

def mostrar_menu() -> None:
    """Imprime las opciones del menú principal en consola."""
    separador = "=" * 45
    print(f"\n{separador}")
    print(f"{'SISTEMA DE GESTIÓN DE INVENTARIOS':^45}")
    print(separador)
    print("  1. Agregar producto")
    print("  2. Eliminar producto")
    print("  3. Actualizar producto")
    print("  4. Buscar producto")
    print("  5. Listar inventario")
    print("  6. Salir")
    print(separador)


def main() -> None:
    """Función principal que ejecuta el bucle del menú interactivo."""
    inventario = Inventario()

    # Productos de ejemplo para facilitar las pruebas
    inventario.agregar_producto(Producto(1, "Laptop HP",      10, 750.00))
    inventario.agregar_producto(Producto(2, "Mouse Logitech",  25, 29.99))
    inventario.agregar_producto(Producto(3, "Teclado Mecánico", 15, 89.99))
    inventario.agregar_producto(Producto(4, "Monitor LG 24\"",   8, 199.99))
    inventario.agregar_producto(Producto(5, "Auriculares Sony",  20, 59.99))

    print("\n  ✓ Sistema iniciado con 5 productos de ejemplo.")

    while True:
        mostrar_menu()
        opcion = input("  Seleccione una opción: ").strip()

        if opcion == "1":
            opcion_agregar(inventario)
        elif opcion == "2":
            opcion_eliminar(inventario)
        elif opcion == "3":
            opcion_actualizar(inventario)
        elif opcion == "4":
            opcion_buscar(inventario)
        elif opcion == "5":
            opcion_listar(inventario)
        elif opcion == "6":
            print("\n  ¡Hasta luego! Sistema cerrado.\n")
            break
        else:
            print("  ✗ Opción no válida. Por favor seleccione entre 1 y 6.")


if __name__ == "__main__":
    main()