# Archivo principal: main.py
# Punto de entrada del sistema de gestión de restaurante.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    """Coordina la creación de objetos y demuestra el funcionamiento del sistema."""
    # Crear la instancia principal del servicio
    mi_restaurante = Restaurante("Sabores Amazónicos")

    # Crear objetos de tipo Producto
    plato1 = Producto("Seco de Pollo", "Plato fuerte", 5.50)
    plato2 = Producto("Maito de Tilapia", "Plato típico", 7.00)
    bebida1 = Producto("Jugo de Maracuyá", "Bebida", 1.75)

    # Agregar productos al restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    # Actualizar la disponibilidad de un producto
    plato2.cambiar_disponibilidad(False)

    # Crear objetos de tipo Cliente
    cliente1 = Cliente("Carlos Méndez", "2200123456", "0991112233")
    cliente2 = Cliente("Ana Torres", "2200654321", "0984445566")

    # Registrar clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # Mostrar la información organizada en consola
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()