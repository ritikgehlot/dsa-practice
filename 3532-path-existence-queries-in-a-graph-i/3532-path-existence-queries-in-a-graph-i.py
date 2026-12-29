class Solution:
    def pathExistenceQueries(self, n: int, nums: list[int],
                             maxDiff: int,
                             queries: list[list[int]]) -> list[bool]:

        group = [0] * n
        current = 0

        for i in range(1, n):
            if nums[i] - nums[i - 1] > maxDiff:
                current += 1

            group[i] = current

        return [group[u] == group[v] for u, v in queries]