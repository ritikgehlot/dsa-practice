class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        s = list(s)
        left, right = 0, len(s) - 1
        ans = 0

        while left < right:
            k = right

            while k > left and s[k] != s[left]:
                k -= 1

            if k == left:
                s[left], s[left + 1] = s[left + 1], s[left]
                ans += 1

            else:
                while k < right:
                    s[k], s[k + 1] = s[k + 1], s[k]
                    k += 1
                    ans += 1

                left += 1
                right -= 1

        return ans