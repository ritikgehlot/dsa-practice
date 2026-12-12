class Solution:
    def maximumMedianSum(self, nums: list[int]) -> int:
        nums.sort(reverse=True)

        k = len(nums) // 3
        ans = 0

        for i in range(k):
            ans += nums[2 * i + 1]

        return ans