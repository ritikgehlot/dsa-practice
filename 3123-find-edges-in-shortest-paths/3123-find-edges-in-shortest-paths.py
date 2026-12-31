import heapq

class Solution:
    def findAnswer(self, n: int,
                   edges: list[list[int]]) -> list[bool]:

        graph = [[] for _ in range(n)]

        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        def dijkstra(start):
            dist = [float('inf')] * n
            dist[start] = 0
            heap = [(0, start)]

            while heap:
                d, u = heapq.heappop(heap)

                if d != dist[u]:
                    continue

                for v, w in graph[u]:
                    nd = d + w

                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(heap, (nd, v))

            return dist

        d1 = dijkstra(0)
        d2 = dijkstra(n - 1)

        shortest = d1[n - 1]

        if shortest == float('inf'):
            return [False] * len(edges)

        return [
            d1[u] + w + d2[v] == shortest
            or d1[v] + w + d2[u] == shortest
            for u, v, w in edges
        ]