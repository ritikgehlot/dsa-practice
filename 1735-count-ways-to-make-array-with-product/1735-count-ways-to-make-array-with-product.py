from math import comb

class Solution:
    def waysToFillArray(self, queries: list[list[int]]) -> list[int]:
        MOD = 10**9 + 7
        ans = []

        for n, k in queries:
            ways = 1
            p = 2

            while p * p <= k:
                count = 0

                while k % p == 0:
                    count += 1
                    k //= p

                if count:
                    ways = ways * comb(n + count - 1, count) % MOD

                p += 1

            if k > 1:
                ways = ways * n % MOD

            ans.append(ways)

        return ans