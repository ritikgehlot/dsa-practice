class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:

        def count(x):
            if x < 0:
                return 0

            return (x + 1) * (x + 2) // 2

        k = limit + 1

        return (
            count(n)
            - 3 * count(n - k)
            + 3 * count(n - 2 * k)
            - count(n - 3 * k)
        )