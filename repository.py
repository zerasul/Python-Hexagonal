from domain import Book
"""Fichero repository.py: Define la interfaz y la implementación del repositorio de libros."""

class BookRepository:
    """Interfaz para el repositorio de libros."""
    def save(self, book:Book):
      """Guarda un libro en el repositorio."""
      pass
    def list(self)-> list[Book]:
       """Devuelve una lista de todos los libros en el repositorio."""
       pass
    def search(self, title:str)-> Book:
       """Busca un libro por su título en el repositorio."""
       pass

class InMemoryBookRepository(BookRepository):
   """Implementación en memoria del repositorio de libros."""
   def __init__(self):
      """Inicializa el repositorio en memoria."""
      super().__init__()
      self.books = []

   def save(self, book):
      """Guarda un libro en el repositorio en memoria."""
      return self.books.append(book)
   
   def list(self)->list[Book]:
      """Devuelve una lista de todos los libros en el repositorio en memoria."""
      return self.books
   
   def search(self, title:str)-> Book:
        """Busca un libro por su título en el repositorio en memoria."""
        for book in self.books:
            if book.title == title:
                return book
        return None