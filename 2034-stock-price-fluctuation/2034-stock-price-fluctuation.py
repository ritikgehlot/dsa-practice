import heapq

class StockPrice:

    def __init__(self):
        self.prices = {}
        self.latest = 0
        self.minHeap = []
        self.maxHeap = []

    def update(self, timestamp: int, price: int) -> None:
        self.prices[timestamp] = price
        self.latest = max(self.latest, timestamp)

        heapq.heappush(self.minHeap, (price, timestamp))
        heapq.heappush(self.maxHeap, (-price, timestamp))

    def current(self) -> int:
        return self.prices[self.latest]

    def maximum(self) -> int:
        while self.maxHeap:
            price, time = self.maxHeap[0]

            if self.prices[time] == -price:
                return -price

            heapq.heappop(self.maxHeap)

    def minimum(self) -> int:
        while self.minHeap:
            price, time = self.minHeap[0]

            if self.prices[time] == price:
                return price

            heapq.heappop(self.minHeap)