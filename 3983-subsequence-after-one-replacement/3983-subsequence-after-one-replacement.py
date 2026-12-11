class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        if n > len(t):
            return False

        a = b = 0

        for ch in t:
            if b < n and s[b] == ch:
                b += 1

            b = max(b, a + 1)

            if a < n and s[a] == ch:
                a += 1

            if b >= n:
                return True

        return False