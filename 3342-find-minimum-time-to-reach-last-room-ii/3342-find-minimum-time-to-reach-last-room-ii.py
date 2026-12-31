import heapq

class Solution:
    def minTimeToReach(self, moveTime: list[list[int]]) -> int:

        m, n = len(moveTime), len(moveTime[0])

        dist = [[float('inf')] * n for _ in range(m)]
        dist[0][0] = 0

        heap = [(0, 0, 0)]

        while heap:
            t, r, c = heapq.heappop(heap)

            if t != dist[r][c]:
                continue

            if r == m - 1 and c == n - 1:
                return t

            step = 1 + (r + c) % 2

            for dr, dc in [(1, 0), (-1, 0),
                           (0, 1), (0, -1)]:

                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    nt = max(t, moveTime[nr][nc]) + step

                    if nt < dist[nr][nc]:
                        dist[nr][nc] = nt
                        heapq.heappush(heap, (nt, nr, nc))

        return -1