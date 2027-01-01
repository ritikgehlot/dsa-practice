class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head

        self.size = 0

    def getNode(self, index):
        if index < self.size // 2:
            curr = self.head.next

            for _ in range(index):
                curr = curr.next

        else:
            curr = self.tail

            for _ in range(self.size - index):
                curr = curr.prev

        return curr

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        return self.getNode(index).val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return

        index = max(0, index)

        nxt = self.getNode(index)
        prev = nxt.prev

        node = Node(val)

        node.prev = prev
        node.next = nxt

        prev.next = node
        nxt.prev = node

        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        node = self.getNode(index)

        node.prev.next = node.next
        node.next.prev = node.prev

        self.size -= 1