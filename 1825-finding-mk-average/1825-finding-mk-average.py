from collections import deque
from sortedcontainers import SortedList

class MKAverage:

    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k

        self.q = deque()
        self.low = SortedList()
        self.mid = SortedList()
        self.high = SortedList()

        self.total = 0

    def addElement(self, num: int) -> None:
        self.q.append(num)

        if self.low and num <= self.low[-1]:
            self.low.add(num)
        elif self.high and num >= self.high[0]:
            self.high.add(num)
        else:
            self.mid.add(num)
            self.total += num

        if len(self.q) > self.m:
            old = self.q.popleft()

            if old in self.low:
                self.low.remove(old)
            elif old in self.high:
                self.high.remove(old)
            else:
                self.mid.remove(old)
                self.total -= old

        while len(self.low) > self.k:
            x = self.low.pop()
            self.mid.add(x)
            self.total += x

        while len(self.high) > self.k:
            x = self.high.pop(0)
            self.mid.add(x)
            self.total += x

        while len(self.low) < self.k and self.mid:
            x = self.mid.pop(0)
            self.low.add(x)
            self.total -= x

        while len(self.high) < self.k and self.mid:
            x = self.mid.pop()
            self.high.add(x)
            self.total -= x

    def calculateMKAverage(self) -> int:
        if len(self.q) < self.m:
            return -1

        return self.total // (self.m - 2 * self.k)