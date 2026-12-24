class OrderedStream:

    def __init__(self, n: int):
        self.stream = [None] * n
        self.ptr = 0

    def insert(self, idKey: int, value: str) -> list[str]:
        self.stream[idKey - 1] = value
        ans = []

        while self.ptr < len(self.stream):
            if self.stream[self.ptr] is None:
                break

            ans.append(self.stream[self.ptr])
            self.ptr += 1

        return ans