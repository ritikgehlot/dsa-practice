from collections import deque

class Solution:
    def countSubarrays(self, nums: list[int], k: int) -> int:
        maxq = deque()
        minq = deque()

        left = 0
        ans = 0

        for right, x in enumerate(nums):

            while maxq and nums[maxq[-1]] <= x:
                maxq.pop()

            while minq and nums[minq[-1]] >= x:
                minq.pop()

            maxq.append(right)
            minq.append(right)

            while (
                (nums[maxq[0]] - nums[minq[0]])
                * (right - left + 1) > k
            ):

                if maxq[0] == left:
                    maxq.popleft()

                if minq[0] == left:
                    minq.popleft()

                left += 1

            ans += right - left + 1

        return ans