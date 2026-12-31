import heapq

class Solution:
    def minimumTime(self, n: int, edges: list[list[int]],
                    disappear: list[int]) -> list[int]:

        graph = [[] for _ in range(n)]

        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        dist = [float('inf')] * n
        dist[0] = 0

        heap = [(0, 0)]

        while heap:
            d, u = heapq.heappop(heap)

            if d != dist[u]:
                continue

            for v, w in graph[u]:
                nd = d + w

                if nd < dist[v] and nd < disappear[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))

        return [
            -1 if d == float('inf') else d
            for d in dist
        ]