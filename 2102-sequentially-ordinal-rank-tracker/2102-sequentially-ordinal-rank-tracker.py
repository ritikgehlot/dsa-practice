from sortedcontainers import SortedList

class SORTracker:

    def __init__(self):
        self.locations = SortedList()
        self.index = 0

    def add(self, name: str, score: int) -> None:
        self.locations.add((-score, name))

    def get(self) -> str:
        ans = self.locations[self.index][1]
        self.index += 1
        return ans