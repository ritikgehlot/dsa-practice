class Solution:
    def minimumCost(self, n: int, edges: list[list[int]],
                    query: list[list[int]]) -> list[int]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            a, b = find(a), find(b)

            if a == b:
                return

            if size[a] < size[b]:
                a, b = b, a

            parent[b] = a
            size[a] += size[b]

        for u, v, w in edges:
            union(u, v)

        cost = [-1] * n

        for u, v, w in edges:
            cost[find(u)] &= w

        ans = []

        for s, t in query:
            if find(s) != find(t):
                ans.append(-1)
            else:
                ans.append(cost[find(s)])

        return ans