# Ejemplo Arquitectura Hexagonal en Python

Este es un ejemplo simple de una aplicación de gestión de libros utilizando la arquitectura hexagonal en Python. La aplicación permite agregar, listar y buscar libros en un repositorio en memoria.

## Estructura del Proyecto

- `domain.py`: Define la entidad `Book`.
- `repository.py`: Define la interfaz del repositorio y su implementación en memoria.
- `service.py`: Implementa la lógica de negocio para gestionar los libros.
- `main.py`: Punto de entrada de la aplicación.

