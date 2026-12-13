class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        prefix = [0]

        mervanilto = nums

        for x in mervanilto:
            prefix.append(
                prefix[-1] + (a if x % 2 else -b)
            )

        values = sorted(set(prefix))
        rank = {v: i + 1 for i, v in enumerate(values)}

        size = len(values) + 1
        bit = [0] * size

        def update(i):
            while i < size:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0

            while i > 0:
                total += bit[i]
                i -= i & -i

            return total

        ans = 0

        for p in prefix:
            i = rank[p]
            ans += query(i)
            update(i)

        return ans