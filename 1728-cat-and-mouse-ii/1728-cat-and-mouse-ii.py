from collections import deque

class Solution:
    def canMouseWin(self, grid: list[str], catJump: int, mouseJump: int) -> bool:
        rows, cols = len(grid), len(grid[0])

        cells = [
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if grid[r][c] != '#'
        ]

        idx = {p: i for i, p in enumerate(cells)}
        n = len(cells)

        for i, (r, c) in enumerate(cells):
            if grid[r][c] == 'M':
                mouse = i
            elif grid[r][c] == 'C':
                cat = i
            elif grid[r][c] == 'F':
                food = i

        def build(jump):
            graph = [[] for _ in range(n)]

            for i, (r, c) in enumerate(cells):
                graph[i].append(i)

                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    for k in range(1, jump + 1):
                        p = (r + dr * k, c + dc * k)

                        if p not in idx:
                            break

                        graph[i].append(idx[p])

            return graph

        mg = build(mouseJump)
        cg = build(catJump)

        # 0 = unknown, 1 = mouse wins, 2 = cat wins
        result = [[[0, 0] for _ in range(n)] for _ in range(n)]
        degree = [
            [[len(mg[m]), len(cg[c])] for c in range(n)]
            for m in range(n)
        ]

        q = deque()

        for m in range(n):
            for c in range(n):
                winner = 0

                if m == c or c == food:
                    winner = 2
                elif m == food:
                    winner = 1

                if winner:
                    for t in range(2):
                        result[m][c][t] = winner
                        q.append((m, c, t, 0))

        while q:
            m, c, t, dist = q.popleft()
            winner = result[m][c][t]

            if (m, c, t) == (mouse, cat, 0):
                return winner == 1 and dist <= 1000

            pt = 1 - t

            if pt == 0:
                previous = ((pm, c) for pm in mg[m])
            else:
                previous = ((m, pc) for pc in cg[c])

            for pm, pc in previous:
                if result[pm][pc][pt]:
                    continue

                if winner == pt + 1:
                    result[pm][pc][pt] = winner
                    q.append((pm, pc, pt, dist + 1))
                else:
                    degree[pm][pc][pt] -= 1

                    if degree[pm][pc][pt] == 0:
                        result[pm][pc][pt] = winner
                        q.append((pm, pc, pt, dist + 1))

        return False