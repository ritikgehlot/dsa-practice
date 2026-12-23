class BookMyShow:

    def __init__(self, n: int, m: int):
        self.n = n
        self.m = m
        self.total = [0] * (4 * n)
        self.mx = [0] * (4 * n)
        self.start = 0
        self._build(1, 0, n - 1)

    def _build(self, p, l, r):
        self.total[p] = (r - l + 1) * self.m
        self.mx[p] = self.m

        if l == r:
            return

        mid = (l + r) // 2
        self._build(p * 2, l, mid)
        self._build(p * 2 + 1, mid + 1, r)

    def _update(self, p, l, r, i, val):
        if l == r:
            self.total[p] -= val
            self.mx[p] -= val
            return

        mid = (l + r) // 2

        if i <= mid:
            self._update(p * 2, l, mid, i, val)
        else:
            self._update(p * 2 + 1, mid + 1, r, i, val)

        self.total[p] = self.total[p * 2] + self.total[p * 2 + 1]
        self.mx[p] = max(self.mx[p * 2], self.mx[p * 2 + 1])

    def _sum(self, p, l, r, end):
        if l > end:
            return 0

        if r <= end:
            return self.total[p]

        mid = (l + r) // 2

        return (
            self._sum(p * 2, l, mid, end)
            + self._sum(p * 2 + 1, mid + 1, r, end)
        )

    def _find(self, p, l, r, k, end):
        if l > end or self.mx[p] < k:
            return -1

        if l == r:
            return l

        mid = (l + r) // 2

        res = self._find(p * 2, l, mid, k, end)

        if res != -1:
            return res

        return self._find(p * 2 + 1, mid + 1, r, k, end)

    def _get(self, p, l, r, i):
        if l == r:
            return self.total[p]

        mid = (l + r) // 2

        if i <= mid:
            return self._get(p * 2, l, mid, i)

        return self._get(p * 2 + 1, mid + 1, r, i)

    def gather(self, k: int, maxRow: int) -> list[int]:
        row = self._find(1, 0, self.n - 1, k, maxRow)

        if row == -1:
            return []

        available = self._get(1, 0, self.n - 1, row)
        seat = self.m - available

        self._update(1, 0, self.n - 1, row, k)

        return [row, seat]

    def scatter(self, k: int, maxRow: int) -> bool:
        if self._sum(1, 0, self.n - 1, maxRow) < k:
            return False

        while k > 0:
            row = self.start
            available = self._get(1, 0, self.n - 1, row)

            take = min(k, available)

            if take:
                self._update(1, 0, self.n - 1, row, take)
                k -= take

            if take == available:
                self.start += 1

        return True