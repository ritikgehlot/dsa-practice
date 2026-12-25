from collections import Counter

class Solution:
    def countAnagrams(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)

        fact = [1] * (n + 1)
        inv = [1] * (n + 1)

        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        inv[n] = pow(fact[n], MOD - 2, MOD)

        for i in range(n, 0, -1):
            inv[i - 1] = inv[i] * i % MOD

        ans = 1

        for word in s.split():
            ways = fact[len(word)]

            for count in Counter(word).values():
                ways = ways * inv[count] % MOD

            ans = ans * ways % MOD

        return ans