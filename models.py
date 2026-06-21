class Book:
    def __init__(self, book_id, title, author, genre):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.available = True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.book_id} - {self.title} ({status})"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_count = 0

    def __str__(self):
        return f"{self.member_id} - {self.name}"