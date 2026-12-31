class Solution:
    def numberOfSets(self, n: int, maxDistance: int,
                     roads: list[list[int]]) -> int:

        INF = float('inf')
        graph = [[INF] * n for _ in range(n)]

        for i in range(n):
            graph[i][i] = 0

        for u, v, w in roads:
            graph[u][v] = min(graph[u][v], w)
            graph[v][u] = min(graph[v][u], w)

        ans = 0

        for mask in range(1 << n):
            nodes = [i for i in range(n) if mask >> i & 1]
            dist = [row[:] for row in graph]

            for k in nodes:
                for i in nodes:
                    for j in nodes:
                        dist[i][j] = min(
                            dist[i][j],
                            dist[i][k] + dist[k][j]
                        )

            if all(
                dist[i][j] <= maxDistance
                for i in nodes for j in nodes
            ):
                ans += 1

        return ans