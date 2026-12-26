import heapq

class Solution:
    def leftmostBuildingQueries(
        self, heights: list[int], queries: list[list[int]]
    ) -> list[int]:

        n = len(heights)
        ans = [-1] * len(queries)
        pending = [[] for _ in range(n)]

        for i, (a, b) in enumerate(queries):
            if a > b:
                a, b = b, a

            if a == b or heights[a] < heights[b]:
                ans[i] = b
            else:
                pending[b].append((heights[a], i))

        heap = []

        for i, h in enumerate(heights):
            while heap and heap[0][0] < h:
                _, idx = heapq.heappop(heap)
                ans[idx] = i

            for query in pending[i]:
                heapq.heappush(heap, query)

        return ans