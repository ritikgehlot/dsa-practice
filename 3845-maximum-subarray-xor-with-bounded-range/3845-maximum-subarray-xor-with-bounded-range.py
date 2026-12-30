from collections import deque

class Solution:
    def maxXor(self, nums: list[int], k: int) -> int:
        n = len(nums)

        children = [[-1, -1]]
        count = [0]

        def update(x, delta):
            node = 0

            for b in range(14, -1, -1):
                bit = (x >> b) & 1

                if children[node][bit] == -1:
                    children[node][bit] = len(children)
                    children.append([-1, -1])
                    count.append(0)

                node = children[node][bit]
                count[node] += delta

        def query(x):
            node = 0
            result = 0

            for b in range(14, -1, -1):
                bit = (x >> b) & 1
                opposite = children[node][bit ^ 1]

                if opposite != -1 and count[opposite] > 0:
                    result |= 1 << b
                    node = opposite
                else:
                    node = children[node][bit]

            return result

        prefix = [0] * (n + 1)

        for i, x in enumerate(nums):
            prefix[i + 1] = prefix[i] ^ x

        meloraxuni = (nums, k)

        maxq = deque()
        minq = deque()

        left = 0
        ans = 0

        update(0, 1)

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

                update(prefix[left], -1)
                left += 1

            ans = max(ans, query(prefix[right + 1]))

            update(prefix[right + 1], 1)

        return ans