class Solution:
    def canReachCorner(self, xCorner: int, yCorner: int,
                       circles: list[list[int]]) -> bool:

        X, Y = xCorner, yCorner
        n = len(circles)
        parent = list(range(n + 2))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            parent[find(a)] = find(b)

        A, B = n, n + 1

        for i, (x, y, r) in enumerate(circles):

            if x*x + y*y <= r*r:
                return False

            if (x-X)**2 + (y-Y)**2 <= r*r:
                return False

            if (x <= r and y <= Y) or (
                abs(y-Y) <= r and x <= X
            ):
                union(i, A)

            if (y <= r and x <= X) or (
                abs(x-X) <= r and y <= Y
            ):
                union(i, B)

            for j in range(i):
                a, b, s = circles[j]

                if (x-a)**2 + (y-b)**2 > (r+s)**2:
                    continue

                if (
                    x*s + a*r < X*(r+s)
                    and y*s + b*r < Y*(r+s)
                ):
                    union(i, j)

            if find(A) == find(B):
                return False

        return True