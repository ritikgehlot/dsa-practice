import heapq

class Solution:
    def minTime(self, n: int, k: int, m: int,
                time: list[int], mul: list[float]) -> float:

        if k == 1 and n > 1:
            return -1.0

        full = (1 << n) - 1

        groups = [[] for _ in range(1 << n)]
        mx = [0] * (1 << n)

        for mask in range(1, full + 1):
            bit = mask & -mask
            i = bit.bit_length() - 1

            mx[mask] = max(mx[mask ^ bit], time[i])

        for mask in range(1, full + 1):
            sub = mask

            while sub:
                if sub.bit_count() <= k:
                    groups[mask].append(sub)

                sub = (sub - 1) & mask

        INF = float('inf')

        dist = [
            [[INF] * 2 for _ in range(m)]
            for _ in range(1 << n)
        ]

        dist[0][0][0] = 0.0
        heap = [(0.0, 0, 0, 0)]

        while heap:
            d, mask, stage, side = heapq.heappop(heap)

            if d > dist[mask][stage][side]:
                continue

            if mask == full:
                return d

            if side == 0:
                remaining = full ^ mask

                for group in groups[remaining]:
                    t = mx[group] * mul[stage]
                    ns = (stage + int(t)) % m
                    nm = mask | group
                    nd = d + t

                    if nd < dist[nm][ns][1]:
                        dist[nm][ns][1] = nd

                        heapq.heappush(
                            heap, (nd, nm, ns, 1)
                        )

            else:
                bits = mask

                while bits:
                    bit = bits & -bits
                    bits ^= bit

                    i = bit.bit_length() - 1

                    t = time[i] * mul[stage]
                    ns = (stage + int(t)) % m
                    nm = mask ^ bit
                    nd = d + t

                    if nd < dist[nm][ns][0]:
                        dist[nm][ns][0] = nd

                        heapq.heappush(
                            heap, (nd, nm, ns, 0)
                        )

        return -1.0