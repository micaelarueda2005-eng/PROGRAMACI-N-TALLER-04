# Módulo: cliente.py
# Define la entidad Cliente del sistema de gestión de restaurante.


class Cliente:
    """Representa a un cliente registrado en el restaurante."""

    def __init__(self, nombre, cedula, telefono):
        # Atributos básicos del cliente
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

    def actualizar_telefono(self, nuevo_telefono):
        """Permite actualizar el número de contacto del cliente."""
        self.telefono = nuevo_telefono

    def __str__(self):
        # Representación en texto del objeto Cliente
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Tel: {self.telefono}"