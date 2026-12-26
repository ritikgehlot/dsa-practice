class Solution:
    def spiralMatrix(
        self, m: int, n: int, head: Optional[ListNode]
    ) -> list[list[int]]:

        matrix = [[-1] * n for _ in range(m)]

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        r = c = d = 0

        while head:
            matrix[r][c] = head.val
            head = head.next

            if not head:
                break

            dr, dc = directions[d]
            nr, nc = r + dr, c + dc

            if (
                nr < 0 or nr >= m
                or nc < 0 or nc >= n
                or matrix[nr][nc] != -1
            ):
                d = (d + 1) % 4
                dr, dc = directions[d]
                nr, nc = r + dr, c + dc

            r, c = nr, nc

        return matrix