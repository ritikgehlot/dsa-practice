class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        values = sorted(set(nums))
        rank = {x: i + 1 for i, x in enumerate(values)}

        size = len(values)
        bit = [0] * (size + 1)

        def update(i):
            while i <= size:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0

            while i > 0:
                total += bit[i]
                i -= i & -i

            return total

        ans = [0] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            r = rank[nums[i]]
            ans[i] = query(r - 1)
            update(r)

        return ans