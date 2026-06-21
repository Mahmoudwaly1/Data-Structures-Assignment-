class QueueNode:
    def __init__(self, member):
        self.member = member
        self.next = None


class BorrowQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, member):
        node = QueueNode(member)

        if self.rear is None:
            self.front = self.rear = node
            return

        self.rear.next = node
        self.rear = node

    def dequeue(self):
        if self.front is None:
            return None

        member = self.front.member
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return member

    def is_empty(self):
        return self.front is None

    def display(self):
        current = self.front

        while current:
            print(current.member)
            current = current.next