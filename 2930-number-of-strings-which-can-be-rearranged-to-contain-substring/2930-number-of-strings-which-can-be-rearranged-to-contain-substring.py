class Solution:
    def stringCount(self, n: int) -> int:
        MOD = 10**9 + 7

        if n < 4:
            return 0

        ans = (
            pow(26, n, MOD)
            - 3 * pow(25, n, MOD)
            + 3 * pow(24, n, MOD)
            - pow(23, n, MOD)
            - n * pow(25, n - 1, MOD)
            + 2 * n * pow(24, n - 1, MOD)
            - n * pow(23, n - 1, MOD)
        )

        return ans % MOD