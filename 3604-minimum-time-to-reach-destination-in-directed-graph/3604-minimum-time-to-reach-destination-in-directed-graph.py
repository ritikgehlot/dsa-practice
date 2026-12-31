import heapq

class Solution:
    def minTime(self, n: int,
                edges: list[list[int]]) -> int:

        graph = [[] for _ in range(n)]

        for u, v, start, end in edges:
            graph[u].append((v, start, end))

        dist = [float('inf')] * n
        dist[0] = 0

        heap = [(0, 0)]

        while heap:
            t, u = heapq.heappop(heap)

            if t != dist[u]:
                continue

            if u == n - 1:
                return t

            for v, start, end in graph[u]:
                departure = max(t, start)

                if departure > end:
                    continue

                arrival = departure + 1

                if arrival < dist[v]:
                    dist[v] = arrival
                    heapq.heappush(heap, (arrival, v))

        return -1