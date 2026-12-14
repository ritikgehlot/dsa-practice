class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(rows):
            dp = [0] * n
            ans = 0

            for row in rows:
                curr = [0] * n

                for j in range(n):
                    if row[j] == 1:
                        curr[j] = 1

                        if 0 < j < n - 1:
                            curr[j] += min(
                                dp[j - 1],
                                dp[j],
                                dp[j + 1]
                            )

                        ans += curr[j] - 1

                dp = curr

            return ans

        return count(grid) + count(reversed(grid))