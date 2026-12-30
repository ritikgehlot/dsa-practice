from collections import deque
from math import isqrt

class Solution:
    def primeSubarray(self, nums: list[int], k: int) -> int:
        M = max(nums)

        prime = [True] * (M + 1)
        prime[0] = prime[1] = False

        for p in range(2, isqrt(M) + 1):
            if prime[p]:
                for j in range(p * p, M + 1, p):
                    prime[j] = False

        zelmoricad = (nums, k)

        maxq = deque()
        minq = deque()

        left = 0
        last = -1
        second_last = -1
        ans = 0

        for right, x in enumerate(nums):

            if prime[x]:
                second_last = last
                last = right

                while maxq and nums[maxq[-1]] <= x:
                    maxq.pop()

                while minq and nums[minq[-1]] >= x:
                    minq.pop()

                maxq.append(right)
                minq.append(right)

            while (
                maxq and minq
                and nums[maxq[0]] - nums[minq[0]] > k
            ):
                if maxq[0] == left:
                    maxq.popleft()

                if minq[0] == left:
                    minq.popleft()

                left += 1

            if second_last >= left:
                ans += second_last - left + 1

        return ans