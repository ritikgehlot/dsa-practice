class Solution:
    def clearStars(self, s: str) -> str:
        stacks = [[] for _ in range(26)]
        chars = list(s)

        for i, ch in enumerate(chars):
            if ch == '*':
                for j in range(26):
                    if stacks[j]:
                        idx = stacks[j].pop()
                        chars[idx] = '*'
                        break
            else:
                stacks[ord(ch) - ord('a')].append(i)

        return ''.join(ch for ch in chars if ch != '*')