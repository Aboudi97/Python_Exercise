from book import Book
from library import Library

def main():
    b1 = Book("1984", "George Orwell", 1949)
    b2 = Book("The Alchemist", "Paulo Coelho", 1988)

    library = Library()
    library.add_book(b1)
    library.add_book(b2)

    print("All Books in Library:")
    library.list_books()

    b1.checkout()

    print("\nAvailable Books:")
    print(library.available_books())

    print("\nFound book:", library.find_book("1984"))

if __name__ == "__main__":
    main()