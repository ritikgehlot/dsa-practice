class Solution:
    def lengthOfLIS(self, nums: list[int], k: int) -> int:
        size = max(nums) + 1
        tree = [0] * (2 * size)

        def update(i, val):
            i += size
            tree[i] = max(tree[i], val)

            while i > 1:
                i //= 2
                tree[i] = max(tree[i * 2], tree[i * 2 + 1])

        def query(l, r):
            l += size
            r += size
            ans = 0

            while l < r:
                if l & 1:
                    ans = max(ans, tree[l])
                    l += 1

                if r & 1:
                    r -= 1
                    ans = max(ans, tree[r])

                l //= 2
                r //= 2

            return ans

        ans = 0

        for x in nums:
            best = query(max(0, x - k), x) + 1
            update(x, best)
            ans = max(ans, best)

        return ans