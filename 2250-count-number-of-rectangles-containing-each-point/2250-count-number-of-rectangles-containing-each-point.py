from bisect import bisect_left

class Solution:
    def countRectangles(
        self, rectangles: list[list[int]], points: list[list[int]]
    ) -> list[int]:

        groups = [[] for _ in range(101)]

        for length, height in rectangles:
            groups[height].append(length)

        for group in groups:
            group.sort()

        ans = []

        for x, y in points:
            count = 0

            for h in range(y, 101):
                group = groups[h]
                count += len(group) - bisect_left(group, x)

            ans.append(count)

        return ans