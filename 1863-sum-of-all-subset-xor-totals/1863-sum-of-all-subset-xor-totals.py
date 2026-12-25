class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        total = 0

        for x in nums:
            total |= x

        return total << (len(nums) - 1)