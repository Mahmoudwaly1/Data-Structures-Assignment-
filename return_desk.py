class ReturnNode:
    def __init__(self, book):
        self.book = book
        self.next = None


class ReturnDesk:
    def __init__(self):
        self.top = None
        self.count = 0

    def log_return(self, book):
        node = ReturnNode(book)

        node.next = self.top
        self.top = node

        self.count += 1

    def undo_last_return(self):
        if self.top is None:
            return None

        book = self.top.book
        self.top = self.top.next

        self.count -= 1

        return book

    def return_count(self):
        return self.count