# Módulo: producto.py
# Define la entidad Producto del sistema de gestión de restaurante.


class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, nombre, categoria, precio, disponible=True):
        # Atributos básicos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, estado):
        """Actualiza si el producto está disponible o agotado."""
        self.disponible = estado

    def __str__(self):
        # Representación legible del producto al imprimir el objeto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"