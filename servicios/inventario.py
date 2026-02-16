"""
servicios/inventario.py
Módulo que contiene la clase Inventario, responsable de gestionar
las operaciones sobre la colección de productos.
"""

from modelos.producto import Producto


class Inventario:
    """
    Clase que gestiona el inventario de productos de la tienda.

    Atributo principal:
        _productos (list[Producto]): Lista que almacena todos los productos.
    """

    def __init__(self):
        """Constructor: inicializa el inventario con una lista vacía."""
        self._productos: list[Producto] = []

    # ── Métodos principales ───────────────────────────────────────────────────

    def agregar_producto(self, producto: Producto) -> bool:
        """
        Añade un nuevo producto al inventario validando que el ID sea único.

        Args:
            producto (Producto): Producto a agregar.

        Returns:
            bool: True si se agregó correctamente, False si el ID ya existe.
        """
        if self._buscar_por_id(producto.get_id()) is not None:
            print(f"  ✗ Ya existe un producto con el ID {producto.get_id()}.")
            return False
        self._productos.append(producto)
        print(f"  ✓ Producto '{producto.get_nombre()}' agregado exitosamente.")
        return True

    def eliminar_producto(self, id: int) -> bool:
        """
        Elimina un producto del inventario según su ID.

        Args:
            id (int): ID del producto a eliminar.

        Returns:
            bool: True si se eliminó, False si no se encontró.
        """
        producto = self._buscar_por_id(id)
        if producto is None:
            print(f"  ✗ No se encontró ningún producto con el ID {id}.")
            return False
        self._productos.remove(producto)
        print(f"  ✓ Producto '{producto.get_nombre()}' eliminado exitosamente.")
        return True

    def actualizar_cantidad(self, id: int, nueva_cantidad: int) -> bool:
        """
        Actualiza la cantidad de un producto identificado por su ID.

        Args:
            id (int): ID del producto.
            nueva_cantidad (int): Nueva cantidad a establecer.

        Returns:
            bool: True si se actualizó, False si no se encontró o el valor es inválido.
        """
        producto = self._buscar_por_id(id)
        if producto is None:
            print(f"  ✗ No se encontró ningún producto con el ID {id}.")
            return False
        try:
            producto.set_cantidad(nueva_cantidad)
            print(
                f"  ✓ Cantidad de '{producto.get_nombre()}' actualizada a {nueva_cantidad}."
            )
            return True
        except ValueError as e:
            print(f"  ✗ Error al actualizar cantidad: {e}")
            return False

    def actualizar_precio(self, id: int, nuevo_precio: float) -> bool:
        """
        Actualiza el precio de un producto identificado por su ID.

        Args:
            id (int): ID del producto.
            nuevo_precio (float): Nuevo precio a establecer.

        Returns:
            bool: True si se actualizó, False si no se encontró o el valor es inválido.
        """
        producto = self._buscar_por_id(id)
        if producto is None:
            print(f"  ✗ No se encontró ningún producto con el ID {id}.")
            return False
        try:
            producto.set_precio(nuevo_precio)
            print(
                f"  ✓ Precio de '{producto.get_nombre()}' actualizado a ${nuevo_precio:.2f}."
            )
            return True
        except ValueError as e:
            print(f"  ✗ Error al actualizar precio: {e}")
            return False

    def buscar_por_nombre(self, nombre: str) -> list[Producto]:
        """
        Busca productos cuyo nombre contenga el término indicado
        (coincidencias parciales, sin distinción de mayúsculas).

        Args:
            nombre (str): Término de búsqueda.

        Returns:
            list[Producto]: Lista de productos que coinciden.
        """
        termino = nombre.strip().lower()
        resultados = [
            p for p in self._productos if termino in p.get_nombre().lower()
        ]
        return resultados

    def mostrar_inventario(self) -> None:
        """Imprime en consola todos los productos registrados en el inventario."""
        if not self._productos:
            print("  El inventario está vacío.")
            return

        separador = "-" * 65
        print(separador)
        print(f"  {'INVENTARIO DE PRODUCTOS':^63}")
        print(separador)
        for producto in self._productos:
            print(f"  {producto}")
        print(separador)
        print(f"  Total de productos: {len(self._productos)}")
        print(separador)

    # ── Método auxiliar privado ───────────────────────────────────────────────

    def _buscar_por_id(self, id: int):
        """
        Busca internamente un producto por su ID.

        Args:
            id (int): ID del producto.

        Returns:
            Producto | None: El producto encontrado o None.
        """
        for producto in self._productos:
            if producto.get_id() == id:
                return producto
        return None