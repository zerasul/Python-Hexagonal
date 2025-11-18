"""Fichero domain.py: Define la clase Book que representa un libro en el sistema."""
class Book:
    """Clase que representa un libro."""
    def __init__(self, title:str, author:str, year:int):
        """Inicializa un libro con título, autor y año de publicación.
        Args:
            title (str): Título del libro.
            author (str): Autor del libro.
            year (int): Año de publicación del libro."""
        self.title=title
        self.author = author
        self.year = year
    