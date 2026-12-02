from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra != rb:
                parent[ra] = rb

        # Connect swappable indices
        for a, b in pairs:
            union(a, b)

        # Group indices by connected component
        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        result = list(s)

        # Sort characters within each component
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, ch in zip(indices, chars):
                result[i] = ch

        return ''.join(result)