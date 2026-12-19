# Taller Semana 4: Organización Modular de un Sistema de Restaurante en Python

## Datos de la estudiante
- **Nombre:** Josselyn Micaela Rueda Balcázar
- **Asignatura:** Programación Orientada a Objetos
- **Tema:** Organización modular en Python (Modelos, Servicios y Archivo Principal)

---

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión de restaurante en Python aplicando **Programación Orientada a Objetos (POO)** y **organización modular**. El sistema permite representar productos del menú y clientes, registrarlos dentro del servicio principal del restaurante, actualizar estados (como la disponibilidad de un plato) y mostrar toda la información de forma organizada en consola.

---

## Estructura del proyecto
```text
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py    # Clase Producto (atributos, cambio de disponibilidad y __str__)
│   │   └── cliente.py     # Clase Cliente (atributos, actualización de teléfono y __str__)
│   ├── servicios/
│   │   └── restaurante.py # Clase Restaurante (gestión de productos y clientes)
│   └── main.py            # Punto de entrada: crea objetos e invoca los servicios
└── README.md
