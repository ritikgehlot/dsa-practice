class Solution:
    def longestString(self, x: int, y: int, z: int) -> int:
        ans = 4 * min(x, y) + 2 * z

        if x != y:
            ans += 2

        return ans