class Solution:
    def maxStability(self, n: int, edges: list[list[int]],
                     k: int) -> int:

        mandatory = []
        optional = []

        for u, v, s, must in edges:
            if must:
                mandatory.append((u, v, s))
            else:
                optional.append((u, v, s))

        def check(target):
            parent = list(range(n))
            size = [1] * n
            components = n

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            def union(a, b):
                nonlocal components

                a, b = find(a), find(b)

                if a == b:
                    return False

                if size[a] < size[b]:
                    a, b = b, a

                parent[b] = a
                size[a] += size[b]
                components -= 1

                return True

            for u, v, s in mandatory:
                if s < target or not union(u, v):
                    return False

            for u, v, s in optional:
                if s >= target:
                    union(u, v)

            upgrades = 0

            for u, v, s in optional:
                if s < target <= 2 * s:
                    if union(u, v):
                        upgrades += 1

                        if upgrades > k:
                            return False

            return components == 1

        left = 1
        right = max((2 * e[2] for e in edges), default=0)
        ans = -1

        while left <= right:
            mid = (left + right) // 2

            if check(mid):
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans