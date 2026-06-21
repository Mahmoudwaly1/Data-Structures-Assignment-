class WishlistNode:
    def __init__(self, book):
        self.book = book
        self.prev = None
        self.next = None


class Wishlist:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_urgent(self, book):
        node = WishlistNode(book)

        if self.head is None:
            self.head = self.tail = node
            return

        node.next = self.head
        self.head.prev = node
        self.head = node

    def add_normal(self, book):
        node = WishlistNode(book)

        if self.tail is None:
            self.head = self.tail = node
            return

        self.tail.next = node
        node.prev = self.tail
        self.tail = node

    def remove(self, book_id):
        current = self.head

        while current:
            if current.book.book_id == book_id:

                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev

                return True

            current = current.next

        return False

    def display(self):
        current = self.head

        while current:
            print(current.book)
            current = current.next