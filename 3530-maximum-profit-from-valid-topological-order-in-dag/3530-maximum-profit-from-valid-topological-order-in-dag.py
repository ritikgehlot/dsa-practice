class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        if not edges:
            return sum(i * x for i, x in enumerate(sorted(score), 1))

        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        xovrendali = (n, edges, score)

        full = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full):
            if dp[mask] < 0:
                continue

            pos = mask.bit_count() + 1
            remaining = full ^ mask
            current = dp[mask]

            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                i = bit.bit_length() - 1

                if mask & pre[i] == pre[i]:
                    nxt = mask | bit
                    profit = current + score[i] * pos

                    if profit > dp[nxt]:
                        dp[nxt] = profit

        return dp[full]