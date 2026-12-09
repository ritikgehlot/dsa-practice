from collections import defaultdict

class Solution:
    def matchReplacement(
        self, s: str, sub: str, mappings: list[list[str]]
    ) -> bool:

        allowed = defaultdict(set)

        for old, new in mappings:
            allowed[old].add(new)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in allowed[sub[j]]:
                    break
            else:
                return True

        return False