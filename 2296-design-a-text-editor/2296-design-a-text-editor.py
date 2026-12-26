class TextEditor:

    def __init__(self):
        self.left = []
        self.right = []

    def addText(self, text: str) -> None:
        self.left.extend(text)

    def deleteText(self, k: int) -> int:
        count = min(k, len(self.left))

        for _ in range(count):
            self.left.pop()

        return count

    def cursorLeft(self, k: int) -> str:
        count = min(k, len(self.left))

        for _ in range(count):
            self.right.append(self.left.pop())

        return ''.join(self.left[-10:])

    def cursorRight(self, k: int) -> str:
        count = min(k, len(self.right))

        for _ in range(count):
            self.left.append(self.right.pop())

        return ''.join(self.left[-10:])