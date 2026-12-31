import heapq

class Solution:
    def minMaxWeight(self, n: int, edges: list[list[int]],
                     threshold: int) -> int:

        graph = [[] for _ in range(n)]

        for u, v, w in edges:
            graph[v].append((u, w))

        dist = [float('inf')] * n
        dist[0] = 0

        heap = [(0, 0)]

        while heap:
            d, u = heapq.heappop(heap)

            if d != dist[u]:
                continue

            for v, w in graph[u]:
                nd = max(d, w)

                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))

        ans = max(dist)

        return -1 if ans == float('inf') else ans