from math import comb

class Solution:
    def numberOfWays(
        self, startPos: int, endPos: int, k: int
    ) -> int:

        MOD = 10**9 + 7
        distance = abs(endPos - startPos)

        if distance > k or (k - distance) % 2:
            return 0

        return comb(k, (k + distance) // 2) % MOD