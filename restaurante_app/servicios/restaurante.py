# Módulo: restaurante.py
# Servicio principal que gestiona los productos y clientes del restaurante.


class Restaurante:
    """Administra el menú de productos y el registro de clientes."""

    def __init__(self, nombre):
        # Nombre del restaurante y listas para almacenar objetos
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto al menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Agrega un objeto Cliente al registro del restaurante."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Muestra todos los productos registrados en consola."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for i, producto in enumerate(self.productos, start=1):
            print(f"{i}. {producto}")

    def mostrar_clientes(self):
        """Muestra todos los clientes registrados en consola."""
        print(f"\n--- CLIENTES REGISTRADOS EN {self.nombre.upper()} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for i, cliente in enumerate(self.clientes, start=1):
            print(f"{i}. {cliente}")