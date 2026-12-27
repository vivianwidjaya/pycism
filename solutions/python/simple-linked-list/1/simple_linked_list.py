class EmptyListException(Exception):
    def __init__(self, message):
        self.message = message


class Node:
    def __init__(self, value, next_node=None):
        self._value = value
        self._next = next_node

    def value(self):
        return self._value

    def next(self):
        return self._next


class LinkedList:
    def __init__(self, values=None):
        self._head = None
        for value in values or []:
            self.push(value)

    def __iter__(self):
        items = []
        current = self._head
        while current:
            items.append(current.value())
            current = current.next()
        return iter(items)

    def __len__(self):
        count = 0
        for item in self:
            count = count + 1
        return count

    def head(self):
        if not self._head:
            raise EmptyListException("The list is empty.")
        return self._head

    def push(self, value):
        self._head = Node(value, self._head)

    def pop(self):
        node = self.head()
        self._head = node.next()
        return node.value()

    def reversed(self):
        return LinkedList(self)
