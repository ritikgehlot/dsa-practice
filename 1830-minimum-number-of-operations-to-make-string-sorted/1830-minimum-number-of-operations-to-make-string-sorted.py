class Solution:
    def makeStringSorted(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)

        fact = [1] * (n + 1)
        inv = [1] * (n + 1)

        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        inv[n] = pow(fact[n], MOD - 2, MOD)

        for i in range(n, 0, -1):
            inv[i - 1] = inv[i] * i % MOD

        freq = [0] * 26
        ans = 0

        for i in range(n - 1, -1, -1):
            c = ord(s[i]) - ord('a')
            freq[c] += 1

            ways = sum(freq[:c]) * fact[n - i - 1] % MOD

            for f in freq:
                ways = ways * inv[f] % MOD

            ans = (ans + ways) % MOD

        return ans