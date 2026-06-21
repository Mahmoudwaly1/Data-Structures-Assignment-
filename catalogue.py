class CatalogueNode:
    def __init__(self, book):
        self.book = book
        self.left = None
        self.right = None


class Catalogue:
    def __init__(self):
        self.root = None

    def add_book(self, book):
        self.root = self._insert(self.root, book)

    def _insert(self, node, book):
        if node is None:
            return CatalogueNode(book)

        if book.book_id < node.book.book_id:
            node.left = self._insert(node.left, book)
        else:
            node.right = self._insert(node.right, book)

        return node

    def get_book(self, book_id):
        return self._search(self.root, book_id)

    def _search(self, node, book_id):
        if node is None:
            return None

        if node.book.book_id == book_id:
            return node.book

        if book_id < node.book.book_id:
            return self._search(node.left, book_id)

        return self._search(node.right, book_id)

    def display_all(self):
        self._inorder(self.root)

    def _inorder(self, node):
        if node:
            self._inorder(node.left)
            print(node.book)
            self._inorder(node.right)

    def filter_genre(self, genre):
        result = []
        self._genre_search(self.root, genre, result)
        return result

    def _genre_search(self, node, genre, result):
        if node:
            self._genre_search(node.left, genre, result)

            if node.book.genre.lower() == genre.lower():
                result.append(node.book)

            self._genre_search(node.right, genre, result)