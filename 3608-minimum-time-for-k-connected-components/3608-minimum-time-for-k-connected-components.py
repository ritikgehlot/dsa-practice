class Solution:
    def minTime(self, n: int, edges: list[list[int]],
                k: int) -> int:

        parent = list(range(n))
        size = [1] * n
        components = n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        edges.sort(key=lambda e: e[2], reverse=True)

        for u, v, time in edges:
            a, b = find(u), find(v)

            if a == b:
                continue

            if size[a] < size[b]:
                a, b = b, a

            parent[b] = a
            size[a] += size[b]
            components -= 1

            if components < k:
                return time

        return 0