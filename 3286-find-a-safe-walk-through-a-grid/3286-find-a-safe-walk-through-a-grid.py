from collections import deque

class Solution:
    def findSafeWalk(self, grid: list[list[int]],
                     health: int) -> bool:

        m, n = len(grid), len(grid[0])

        dist = [[float('inf')] * n for _ in range(m)]
        dist[0][0] = grid[0][0]

        if dist[0][0] >= health:
            return False

        q = deque([(grid[0][0], 0, 0)])

        while q:
            d, r, c = q.popleft()

            if d != dist[r][c]:
                continue

            if r == m - 1 and c == n - 1:
                return True

            for dr, dc in [(1, 0), (-1, 0),
                           (0, 1), (0, -1)]:

                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    w = grid[nr][nc]
                    nd = d + w

                    if nd < dist[nr][nc] and nd < health:
                        dist[nr][nc] = nd

                        if w == 0:
                            q.appendleft((nd, nr, nc))
                        else:
                            q.append((nd, nr, nc))

        return False