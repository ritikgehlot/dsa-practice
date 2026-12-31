import heapq
from math import isqrt

class Solution:
    def minOperations(self, n: int, m: int) -> int:

        limit = 10 ** len(str(n))

        prime = [True] * limit
        prime[0] = prime[1] = False

        for p in range(2, isqrt(limit - 1) + 1):
            if prime[p]:
                for j in range(p * p, limit, p):
                    prime[j] = False

        if prime[n] or prime[m]:
            return -1

        dist = [float('inf')] * limit
        dist[n] = n

        heap = [(n, n)]

        while heap:
            cost, x = heapq.heappop(heap)

            if cost != dist[x]:
                continue

            if x == m:
                return cost

            digits = list(str(x))

            for i, ch in enumerate(digits):
                d = int(ch)

                for change in (-1, 1):
                    nd = d + change

                    if not 0 <= nd <= 9:
                        continue

                    if i == 0 and nd == 0:
                        continue

                    digits[i] = str(nd)
                    y = int(''.join(digits))
                    digits[i] = ch

                    if prime[y]:
                        continue

                    nc = cost + y

                    if nc < dist[y]:
                        dist[y] = nc
                        heapq.heappush(heap, (nc, y))

        return -1