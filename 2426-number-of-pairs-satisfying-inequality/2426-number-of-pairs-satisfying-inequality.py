from bisect import bisect_right

class Solution:
    def numberOfPairs(
        self, nums1: list[int], nums2: list[int], diff: int
    ) -> int:

        arr = [a - b for a, b in zip(nums1, nums2)]
        values = sorted(set(arr))
        rank = {x: i + 1 for i, x in enumerate(values)}

        n = len(values)
        bit = [0] * (n + 1)

        def update(i):
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            ans = 0

            while i > 0:
                ans += bit[i]
                i -= i & -i

            return ans

        ans = 0

        for x in arr:
            pos = bisect_right(values, x + diff)
            ans += query(pos)
            update(rank[x])

        return ans