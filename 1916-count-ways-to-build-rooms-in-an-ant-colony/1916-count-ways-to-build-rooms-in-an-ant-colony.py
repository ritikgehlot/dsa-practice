class Solution:
    def waysToBuildRooms(self, prevRoom: list[int]) -> int:
        MOD = 10**9 + 7
        n = len(prevRoom)

        children = [[] for _ in range(n)]

        for i in range(1, n):
            children[prevRoom[i]].append(i)

        order = [0]

        for u in order:
            order.extend(children[u])

        size = [1] * n

        for u in reversed(order):
            for v in children[u]:
                size[u] += size[v]

        numerator = 1
        denominator = 1

        for i in range(1, n + 1):
            numerator = numerator * i % MOD

        for x in size:
            denominator = denominator * x % MOD

        return numerator * pow(
            denominator, MOD - 2, MOD
        ) % MOD