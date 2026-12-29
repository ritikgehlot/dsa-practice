class Solution:
    def countComponents(self, nums: list[int],
                        threshold: int) -> int:

        parent = list(range(threshold + 1))
        size = [1] * (threshold + 1)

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

        isolated = 0

        for x in nums:
            if x > threshold:
                isolated += 1
                continue

            for multiple in range(x * 2, threshold + 1, x):
                union(x, multiple)

        roots = {
            find(x) for x in nums if x <= threshold
        }

        return isolated + len(roots)