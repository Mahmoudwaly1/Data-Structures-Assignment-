from catalogue import Catalogue
from borrow_queue import BorrowQueue
from return_desk import ReturnDesk


class Library:
    def __init__(self):
        self.catalogue = Catalogue()
        self.return_desk = ReturnDesk()

        # Queue لكل كتاب
        self.borrow_queues = {}

    def add_book(self, book):
        self.catalogue.add_book(book)

    def borrow_book(self, member, book_id):

        if member.borrowed_count >= 3:
            print("Borrow limit reached.")
            return

        book = self.catalogue.get_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if book.available:

            book.available = False
            member.borrowed_count += 1

            print(f"{member.name} borrowed {book.title}")

        else:

            if book_id not in self.borrow_queues:
                self.borrow_queues[book_id] = BorrowQueue()

            self.borrow_queues[book_id].enqueue(member)

            print("Added to waiting queue.")

    def return_book(self, member, book_id):

        book = self.catalogue.get_book(book_id)

        if book is None:
            return

        member.borrowed_count -= 1

        self.return_desk.log_return(book)

        if book_id in self.borrow_queues:

            queue = self.borrow_queues[book_id]

            if not queue.is_empty():

                next_member = queue.dequeue()

                next_member.borrowed_count += 1

                print(
                    f"{next_member.name} automatically borrowed {book.title}"
                )

                return

        book.available = True

    def undo_last_return(self):

        book = self.return_desk.undo_last_return()

        if book:
            book.available = False
            print("Undo successful")