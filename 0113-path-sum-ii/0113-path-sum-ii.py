class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> list[list[int]]:
        ans = []
        path = []

        def dfs(node, remaining):
            if not node:
                return

            path.append(node.val)
            remaining -= node.val

            if not node.left and not node.right:
                if remaining == 0:
                    ans.append(path[:])

            dfs(node.left, remaining)
            dfs(node.right, remaining)

            path.pop()

        dfs(root, targetSum)
        return ans