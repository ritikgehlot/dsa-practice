class Solution:
    def triangularSum(self, nums: list[int]) -> int:
        n = len(nums)

        for length in range(n - 1, 0, -1):
            for i in range(length):
                nums[i] = (nums[i] + nums[i + 1]) % 10

        return nums[0]