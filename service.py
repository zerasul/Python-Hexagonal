from repository import BookRepository
from domain import Book
"""Fichero service.py: Define la lógica de negocio para la gestión de libros."""

class BookService:
    """Servicio para la gestión de libros."""
    def __init__(self, repository:BookRepository):
        """Inicializa el servicio con un repositorio de libros.
        Args:
            repository (BookRepository): Repositorio de libros.
        """
        self.repository = repository

    def save(self,title:str, author:str, year:int):
        """Crea y guarda un libro en el repositorio.
        Args:
            title (str): Título del libro.
            author (str): Autor del libro.
            year (int): Año de publicación del libro."""
        book = Book(title,author,year)
        self.repository.save(book)