class Node:
    def __init__(self, count=0):
        self.count = count
        self.keys = set()
        self.prev = None
        self.next = None


class AllOne:

    def __init__(self):
        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head

        self.nodes = {}

    def insertAfter(self, node, newNode):
        newNode.prev = node
        newNode.next = node.next
        node.next.prev = newNode
        node.next = newNode

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def inc(self, key: str) -> None:
        if key not in self.nodes:
            node = self.head.next

            if node == self.tail or node.count != 1:
                node = Node(1)
                self.insertAfter(self.head, node)

            node.keys.add(key)
            self.nodes[key] = node

        else:
            curr = self.nodes[key]
            nxt = curr.next

            if nxt == self.tail or nxt.count != curr.count + 1:
                nxt = Node(curr.count + 1)
                self.insertAfter(curr, nxt)

            nxt.keys.add(key)
            self.nodes[key] = nxt

            curr.keys.remove(key)

            if not curr.keys:
                self.remove(curr)

    def dec(self, key: str) -> None:
        curr = self.nodes[key]

        if curr.count == 1:
            del self.nodes[key]

        else:
            prev = curr.prev

            if prev == self.head or prev.count != curr.count - 1:
                prev = Node(curr.count - 1)
                self.insertAfter(curr.prev, prev)

            prev.keys.add(key)
            self.nodes[key] = prev

        curr.keys.remove(key)

        if not curr.keys:
            self.remove(curr)

    def getMaxKey(self) -> str:
        if self.tail.prev == self.head:
            return ""

        return next(iter(self.tail.prev.keys))

    def getMinKey(self) -> str:
        if self.head.next == self.tail:
            return ""

        return next(iter(self.head.next.keys))