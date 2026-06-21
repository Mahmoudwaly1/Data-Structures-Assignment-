from library import Library
from data import BOOKS, MEMBERS


library = Library()

for book in BOOKS:
    library.add_book(book)

while True:

    print("\n1. Display Catalogue")
    print("2. Search Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Undo Return")
    print("6. Exit")

    choice = input("Choice: ")

    if choice == "1":
        library.catalogue.display_all()

    elif choice == "2":

        book_id = int(input("Book ID: "))

        book = library.catalogue.get_book(book_id)

        print(book if book else "Not Found")

    elif choice == "3":

        member_id = int(input("Member ID: "))
        book_id = int(input("Book ID: "))

        member = MEMBERS[member_id - 1]

        library.borrow_book(member, book_id)

    elif choice == "4":

        member_id = int(input("Member ID: "))
        book_id = int(input("Book ID: "))

        member = MEMBERS[member_id - 1]

        library.return_book(member, book_id)

    elif choice == "5":

        library.undo_last_return()

    elif choice == "6":
        break