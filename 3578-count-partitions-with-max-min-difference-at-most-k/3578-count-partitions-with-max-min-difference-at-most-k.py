from collections import deque

class Solution:
    def countPartitions(self, nums: list[int], k: int) -> int:
        MOD = 10**9 + 7
        n = len(nums)

        dp = [0] * (n + 1)
        prefix = [0] * (n + 2)

        dp[0] = 1
        prefix[1] = 1

        maxq = deque()
        minq = deque()
        left = 0

        for right, x in enumerate(nums):

            while maxq and nums[maxq[-1]] <= x:
                maxq.pop()

            while minq and nums[minq[-1]] >= x:
                minq.pop()

            maxq.append(right)
            minq.append(right)

            while nums[maxq[0]] - nums[minq[0]] > k:

                if maxq[0] == left:
                    maxq.popleft()

                if minq[0] == left:
                    minq.popleft()

                left += 1

            dp[right + 1] = (
                prefix[right + 1] - prefix[left]
            ) % MOD

            prefix[right + 2] = (
                prefix[right + 1] + dp[right + 1]
            ) % MOD

        return dp[n]