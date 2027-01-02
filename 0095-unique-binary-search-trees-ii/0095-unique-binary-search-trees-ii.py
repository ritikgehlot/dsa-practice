from functools import lru_cache

class Solution:
    def generateTrees(self, n: int) -> list[Optional[TreeNode]]:

        @lru_cache(None)
        def build(left, right):
            if left > right:
                return [None]

            result = []

            for root in range(left, right + 1):
                leftTrees = build(left, root - 1)
                rightTrees = build(root + 1, right)

                for l in leftTrees:
                    for r in rightTrees:
                        node = TreeNode(root)
                        node.left = l
                        node.right = r
                        result.append(node)

            return result

        return build(1, n)