from collections import deque

class Solution:
    def findMaxPathScore(self, edges: list[list[int]],
                         online: list[bool], k: int) -> int:

        n = len(online)
        graph = [[] for _ in range(n)]
        indegree = [0] * n
        weights = set()

        for u, v, w in edges:
            if online[u] and online[v]:
                graph[u].append((v, w))
                indegree[v] += 1
                weights.add(w)

        if not weights:
            return -1

        q = deque(
            i for i in range(n)
            if online[i] and indegree[i] == 0
        )

        order = []

        while q:
            u = q.popleft()
            order.append(u)

            for v, w in graph[u]:
                indegree[v] -= 1

                if indegree[v] == 0:
                    q.append(v)

        def check(target):
            dist = [k + 1] * n
            dist[0] = 0

            for u in order:
                if dist[u] > k:
                    continue

                for v, w in graph[u]:
                    if w >= target:
                        nd = dist[u] + w

                        if nd < dist[v]:
                            dist[v] = nd

            return dist[n - 1] <= k

        weights = sorted(weights)

        left = 0
        right = len(weights) - 1
        ans = -1

        while left <= right:
            mid = (left + right) // 2

            if check(weights[mid]):
                ans = weights[mid]
                left = mid + 1
            else:
                right = mid - 1

        return ans