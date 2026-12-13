class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        n = len(nums)
        unlocks = 0
        mx = 0

        for i, x in enumerate(nums):
            mx = max(mx, x)

            if locked[i] and (x != i + 1 or mx != i + 1):
                unlocks += 1

        if unlocks > k:
            return -1

        bit = [0] * (n + 1)

        def update(i):
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0

            while i > 0:
                total += bit[i]
                i -= i & -i

            return total

        swaps = 0

        for x in reversed(nums):
            swaps += query(x - 1)
            update(x)

        return swaps + unlocks