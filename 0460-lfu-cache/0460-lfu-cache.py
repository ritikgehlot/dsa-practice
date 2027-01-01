from collections import defaultdict, OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.values = {}
        self.freq = {}
        self.groups = defaultdict(OrderedDict)
        self.minFreq = 0

    def update(self, key):
        f = self.freq[key]

        del self.groups[f][key]

        if not self.groups[f]:
            del self.groups[f]

            if self.minFreq == f:
                self.minFreq += 1

        self.freq[key] = f + 1
        self.groups[f + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.values:
            return -1

        self.update(key)

        return self.values[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.values:
            self.values[key] = value
            self.update(key)
            return

        if len(self.values) == self.capacity:
            old, _ = self.groups[self.minFreq].popitem(
                last=False
            )

            if not self.groups[self.minFreq]:
                del self.groups[self.minFreq]

            del self.values[old]
            del self.freq[old]

        self.values[key] = value
        self.freq[key] = 1
        self.groups[1][key] = None
        self.minFreq = 1