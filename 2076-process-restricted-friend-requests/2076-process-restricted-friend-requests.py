class Solution:
    def friendRequests(
        self,
        n: int,
        restrictions: list[list[int]],
        requests: list[list[int]]
    ) -> list[bool]:

        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx = find(x)
            ry = find(y)

            if rx == ry:
                return

            if size[rx] < size[ry]:
                rx, ry = ry, rx

            parent[ry] = rx
            size[rx] += size[ry]

        result = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                result.append(True)
                continue

            valid = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == ru and ry == rv) or \
                   (rx == rv and ry == ru):
                    valid = False
                    break

            result.append(valid)

            if valid:
                union(ru, rv)

        return result