class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums = sorted(map(abs, nums), reverse=True)

        return nums[0] * nums[1] * 100000