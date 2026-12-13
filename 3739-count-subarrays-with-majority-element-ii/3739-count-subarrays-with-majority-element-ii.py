class Solution:
    def countMajoritySubarrays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        size = 2 * n + 3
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

        prefix = n + 1
        ans = 0

        update(prefix)

        for x in nums:
            prefix += 1 if x == target else -1

            ans += query(prefix - 1)
            update(prefix)

        return ans