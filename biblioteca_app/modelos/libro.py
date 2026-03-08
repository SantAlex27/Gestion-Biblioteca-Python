class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # El título y autor se guardan en una tupla (inmutable)
        self.info_basica = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.info_basica[0]} por {self.info_basica[1]} (ISBN: {self.isbn})"