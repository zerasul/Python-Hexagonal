from service import BookService
from repository import InMemoryBookRepository
"""Fichero main.py: Punto de entrada de la aplicación de gestión de libros."""
repository = InMemoryBookRepository()
bookservice= BookService(repository)
bookservice.save("hola","aaa",1234)