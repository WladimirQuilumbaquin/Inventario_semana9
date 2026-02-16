"""
modelos/producto.py
Módulo que contiene la clase Producto, que representa la entidad
principal del sistema de gestión de inventarios.
"""


class Producto:
    """
    Clase que representa un producto dentro del inventario.

    Atributos:
        _id (int): Identificador único del producto.
        _nombre (str): Nombre del producto.
        _cantidad (int): Cantidad disponible en inventario.
        _precio (float): Precio unitario del producto.
    """

    def __init__(self, id: int, nombre: str, cantidad: int, precio: float):
        """
        Constructor de la clase Producto.

        Args:
            id (int): Identificador único del producto.
            nombre (str): Nombre del producto.
            cantidad (int): Cantidad disponible.
            precio (float): Precio unitario.
        """
        self._id = id
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # ── Getters ──────────────────────────────────────────────────────────────

    def get_id(self) -> int:
        """Retorna el ID del producto."""
        return self._id

    def get_nombre(self) -> str:
        """Retorna el nombre del producto."""
        return self._nombre

    def get_cantidad(self) -> int:
        """Retorna la cantidad disponible del producto."""
        return self._cantidad

    def get_precio(self) -> float:
        """Retorna el precio unitario del producto."""
        return self._precio

    # ── Setters ──────────────────────────────────────────────────────────────

    def set_nombre(self, nombre: str) -> None:
        """
        Actualiza el nombre del producto.

        Args:
            nombre (str): Nuevo nombre del producto.
        """
        self._nombre = nombre

    def set_cantidad(self, cantidad: int) -> None:
        """
        Actualiza la cantidad disponible del producto.

        Args:
            cantidad (int): Nueva cantidad (debe ser >= 0).

        Raises:
            ValueError: Si la cantidad es negativa.
        """
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self._cantidad = cantidad

    def set_precio(self, precio: float) -> None:
        """
        Actualiza el precio del producto.

        Args:
            precio (float): Nuevo precio (debe ser > 0).

        Raises:
            ValueError: Si el precio no es positivo.
        """
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = precio

    # ── Representación ───────────────────────────────────────────────────────

    def __str__(self) -> str:
        """Representación legible del producto."""
        return (
            f"ID: {self._id:<6} | "
            f"Nombre: {self._nombre:<20} | "
            f"Cantidad: {self._cantidad:<6} | "
            f"Precio: ${self._precio:.2f}"
        )