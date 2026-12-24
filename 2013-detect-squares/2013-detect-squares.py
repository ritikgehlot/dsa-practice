from collections import defaultdict, Counter

class DetectSquares:

    def __init__(self):
        self.points = defaultdict(Counter)

    def add(self, point: list[int]) -> None:
        x, y = point
        self.points[x][y] += 1

    def count(self, point: list[int]) -> int:
        x, y = point
        ans = 0

        if x not in self.points:
            return 0

        for ny, cnt in self.points[x].items():
            if ny == y:
                continue

            d = ny - y

            for nx in (x + d, x - d):
                if nx in self.points:
                    ans += (
                        cnt
                        * self.points[nx][y]
                        * self.points[nx][ny]
                    )

        return ans