class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def append(self, data):
        new_node = Node(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node

    def get_at_position(self, position):
        """1-indexed"""
        if position < 1:
            return None

        current = self.head
        counter = 1

        while current and counter < position:
            current = current.next
            counter += 1

        return current.data if current else None

    def delete_at_position(self, position):
        """1-indexed delete"""
        if self.is_empty() or position < 1:
            return False

        # Delete head
        if position == 1:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        current = self.head
        counter = 1

        # Move to node BEFORE the one we want to delete
        while current and counter < position - 1:
            current = current.next
            counter += 1

        if current is None or current.next is None:
            return False

        node_to_delete = current.next
        current.next = node_to_delete.next

        # If deleting the tail
        if node_to_delete == self.tail:
            self.tail = current

        return True

    def size(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
