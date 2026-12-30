from collections import deque, defaultdict
from bisect import bisect_left, bisect_right

class Router:

    def __init__(self, memoryLimit: int):
        self.limit = memoryLimit
        self.queue = deque()
        self.packets = set()
        self.times = defaultdict(list)
        self.start = defaultdict(int)

    def addPacket(self, source: int, destination: int,
                  timestamp: int) -> bool:

        packet = (source, destination, timestamp)

        if packet in self.packets:
            return False

        if len(self.queue) == self.limit:
            self.forwardPacket()

        self.queue.append(packet)
        self.packets.add(packet)
        self.times[destination].append(timestamp)

        return True

    def forwardPacket(self) -> list[int]:
        if not self.queue:
            return []

        packet = self.queue.popleft()
        self.packets.remove(packet)

        source, destination, timestamp = packet
        self.start[destination] += 1

        return list(packet)

    def getCount(self, destination: int,
                 startTime: int, endTime: int) -> int:

        times = self.times[destination]
        start = self.start[destination]

        left = bisect_left(times, startTime, lo=start)
        right = bisect_right(times, endTime, lo=start)

        return right - left