class Library:

    def __init__(self, books_list, books_borrowed, opening_hours, opening_days):
        self.__books_list = books_list
        self.books_borrowed = books_borrowed
        self.opening_hours = opening_hours
        self.opening_days = opening_days

    def add_book(self):
        self.__books_list.append(self.id_checker())

    def id_checker(self):
        all_books = self.__books_list + self.books_borrowed
        if len(all_books) == 0:
            return '1'.zfill(6)
        else:
            return str(int(max(all_books))+1).zfill(6)
    def check_book_lists(self):
        print(self.__books_list)

    def borrow_book(self, id_book):
        index_bookshelf = self.__books_list.index(id_book)
        self.books_borrowed.append(self.__books_list[index_bookshelf])
        self.__books_list.pop(index_bookshelf)

    def return_book(self, id_book):
        if isinstance(id_book, str) and len(id_book) == 6 and self.is_book_on_list(id_book, self.books_borrowed):
            self.__books_list.append(self.books_borrowed.pop(self.books_borrowed.index(id_book)))
        else:
            return print('Błąd!')

    def is_book_on_list(self, id_book, lista):
        try:
            lista.index(id_book)
        except ValueError:
            return "Taka książka nie była wypożyczona"
        finally:
            return True


    def all_books_list(self):
        print(
            f"Książki w bibliotece: {self.__books_list}, ksiązki wypożyczone: {self.books_borrowed}"
        )

    def __str__(self):
        return f"Lista: {self.__books_list}, wypożyczone {self.books_borrowed}, otwarcie: {self.opening_hours}, dni otwarcia: {self.opening_days}"


if __name__ == "__main__":
    biblioteka = Library(
        books_list=[]
        , books_borrowed=[]
        , opening_hours=['7:17']
        , opening_days=[1, 2, 3, 4, 5]
    )

    biblioteka.add_book()
    biblioteka.add_book()
    biblioteka.add_book()
    biblioteka.check_book_lists()
    biblioteka.borrow_book('000001')
    biblioteka.all_books_list()
    biblioteka.return_book(id_book='000001')
    biblioteka.all_books_list()


