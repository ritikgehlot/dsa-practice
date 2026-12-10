class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            index = pos.pop(old)
            nums[index] = new
            pos[new] = index

        return nums