class Solution:
    def processQueries(self, c: int,
                       connections: list[list[int]],
                       queries: list[list[int]]) -> list[int]:

        parent = list(range(c + 1))
        size = [1] * (c + 1)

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

        for u, v in connections:
            union(u, v)

        groups = [[] for _ in range(c + 1)]
        roots = [0] * (c + 1)

        for i in range(1, c + 1):
            roots[i] = find(i)
            groups[roots[i]].append(i)

        ptr = [0] * (c + 1)
        online = [True] * (c + 1)
        ans = []

        for typ, x in queries:

            if typ == 2:
                online[x] = False

            elif online[x]:
                ans.append(x)

            else:
                root = roots[x]
                group = groups[root]

                while (
                    ptr[root] < len(group)
                    and not online[group[ptr[root]]]
                ):
                    ptr[root] += 1

                if ptr[root] == len(group):
                    ans.append(-1)
                else:
                    ans.append(group[ptr[root]])

        return ans