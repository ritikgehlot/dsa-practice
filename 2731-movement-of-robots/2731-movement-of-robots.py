class Solution:
    def sumDistance(self, nums: list[int], s: str, d: int) -> int:
        MOD = 10**9 + 7
        positions = []

        for x, direction in zip(nums, s):
            if direction == 'R':
                positions.append(x + d)
            else:
                positions.append(x - d)

        positions.sort()

        ans = 0
        prefix = 0

        for i, x in enumerate(positions):
            ans = (ans + i * x - prefix) % MOD
            prefix += x

        return ans