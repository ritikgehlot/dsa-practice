from collections import deque

class Solution:
    def minPartitionScore(self, nums: list[int], k: int) -> int:
        n = len(nums)

        prefix = [0] * (n + 1)

        for i, x in enumerate(nums, 1):
            prefix[i] = prefix[i - 1] + x

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0

        def value(line, x):
            m, b = line
            return m * x + b

        def bad(a, b, c):
            return (
                (b[1] - a[1]) * (b[0] - c[0])
                >=
                (c[1] - b[1]) * (a[0] - b[0])
            )

        for parts in range(1, k + 1):
            ndp = [INF] * (n + 1)
            hull = deque()

            for i in range(parts, n + 1):
                j = i - 1

                if dp[j] != INF:
                    p = prefix[j]

                    line = (
                        -2 * p,
                        dp[j] + p * p - p
                    )

                    while len(hull) >= 2 and bad(
                        hull[-2], hull[-1], line
                    ):
                        hull.pop()

                    hull.append(line)

                x = prefix[i]

                while len(hull) >= 2 and (
                    value(hull[0], x) >= value(hull[1], x)
                ):
                    hull.popleft()

                if hull:
                    ndp[i] = x * x + x + value(hull[0], x)

            dp = ndp

        return dp[n] // 2