class Solution:
    def numberOfComponents(self, properties: list[list[int]],
                           k: int) -> int:

        n = len(properties)
        parent = list(range(n))
        size = [1] * n
        masks = []

        for row in properties:
            mask = 0

            for x in row:
                mask |= 1 << x

            masks.append(mask)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = n

        for i in range(n):
            for j in range(i):
                if (masks[i] & masks[j]).bit_count() >= k:
                    a, b = find(i), find(j)

                    if a != b:
                        if size[a] < size[b]:
                            a, b = b, a

                        parent[b] = a
                        size[a] += size[b]
                        ans -= 1

        return ans