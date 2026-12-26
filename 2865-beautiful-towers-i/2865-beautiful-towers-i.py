class Solution:
    def maximumSumOfHeights(self, maxHeights: list[int]) -> int:
        n = len(maxHeights)
        ans = 0

        for i in range(n):
            total = maxHeights[i]
            height = maxHeights[i]

            for j in range(i - 1, -1, -1):
                height = min(height, maxHeights[j])
                total += height

            height = maxHeights[i]

            for j in range(i + 1, n):
                height = min(height, maxHeights[j])
                total += height

            ans = max(ans, total)

        return ans