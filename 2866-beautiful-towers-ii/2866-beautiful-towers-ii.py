class Solution:
    def maximumSumOfHeights(self, maxHeights: list[int]) -> int:
        n = len(maxHeights)
        left = [0] * n
        right = [0] * n
        stack = []

        for i, h in enumerate(maxHeights):
            while stack and maxHeights[stack[-1]] > h:
                stack.pop()

            if stack:
                j = stack[-1]
                left[i] = left[j] + (i - j) * h
            else:
                left[i] = (i + 1) * h

            stack.append(i)

        stack.clear()

        for i in range(n - 1, -1, -1):
            h = maxHeights[i]

            while stack and maxHeights[stack[-1]] > h:
                stack.pop()

            if stack:
                j = stack[-1]
                right[i] = right[j] + (j - i) * h
            else:
                right[i] = (n - i) * h

            stack.append(i)

        return max(
            left[i] + right[i] - maxHeights[i]
            for i in range(n)
        )