class Solution:
    def goodTriplets(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        pos = [0] * n

        for i, x in enumerate(nums2):
            pos[x] = i

        bit = [0] * (n + 1)

        def update(i):
            i += 1
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            i += 1
            ans = 0

            while i > 0:
                ans += bit[i]
                i -= i & -i

            return ans

        ans = 0

        for i, x in enumerate(nums1):
            p = pos[x]

            left = query(p - 1)
            right = n - 1 - p - (i - left)

            ans += left * right
            update(p)

        return ans