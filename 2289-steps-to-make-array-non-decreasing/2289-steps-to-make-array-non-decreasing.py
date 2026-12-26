class Solution:
    def totalSteps(self, nums: list[int]) -> int:
        stack = []
        ans = 0

        for x in nums:
            steps = 0

            while stack and stack[-1][0] <= x:
                steps = max(steps, stack.pop()[1])

            if stack:
                steps += 1
            else:
                steps = 0

            ans = max(ans, steps)
            stack.append((x, steps))

        return ans