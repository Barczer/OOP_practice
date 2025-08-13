class Book:

    def __init__(self, title, author, year, number_of_page, id_book):
        self.title = title
        self.author = author
        self.year = year
        self.number_of_page = number_of_page
        self.id_book = id_book

    def __repr__(self):
        print(f"Książka: {self.title} autora: {self.author} wydana w roku: {self.year} z {self.number_of_page} strona. ID: {self.id_book}")


if __name__ == "__main__":
    ksiazka_1 = Book(title='Silos', year=2010, author='Howey', number_of_page=350, id_book='1'.zfill(6))
    ksiazka_2 = Book(title='Pył', year=2012, author='Howey', number_of_page=325, id_book='2'.zfill(6))

    ksiazka_1.__repr__()
    ksiazka_2.__repr__()