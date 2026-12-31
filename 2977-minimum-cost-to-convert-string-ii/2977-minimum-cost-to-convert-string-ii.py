class Solution:
    def minimumCost(self, source: str, target: str,
                    original: list[str], changed: list[str],
                    cost: list[int]) -> int:

        INF = float('inf')
        ids = {}
        trie = {}

        def insert(s):
            if s not in ids:
                ids[s] = len(ids)

                node = trie

                for ch in s:
                    node = node.setdefault(ch, {})

                node['#'] = ids[s]

            return ids[s]

        for a, b in zip(original, changed):
            insert(a)
            insert(b)

        m = len(ids)
        dist = [[INF] * m for _ in range(m)]

        for i in range(m):
            dist[i][i] = 0

        for a, b, c in zip(original, changed, cost):
            u, v = ids[a], ids[b]
            dist[u][v] = min(dist[u][v], c)

        for k in range(m):
            for i in range(m):
                if dist[i][k] == INF:
                    continue

                for j in range(m):
                    d = dist[i][k] + dist[k][j]

                    if d < dist[i][j]:
                        dist[i][j] = d

        n = len(source)
        dp = [INF] * (n + 1)
        dp[0] = 0

        for i in range(n):
            if dp[i] == INF:
                continue

            if source[i] == target[i]:
                dp[i + 1] = min(dp[i + 1], dp[i])

            p = trie
            q = trie

            for j in range(i, n):
                p = p.get(source[j])
                q = q.get(target[j])

                if p is None or q is None:
                    break

                if '#' in p and '#' in q:
                    d = dist[p['#']][q['#']]

                    dp[j + 1] = min(
                        dp[j + 1],
                        dp[i] + d
                    )

        return dp[n] if dp[n] != INF else -1