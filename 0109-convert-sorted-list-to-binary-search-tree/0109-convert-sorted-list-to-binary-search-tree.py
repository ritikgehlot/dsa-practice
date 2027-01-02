class Solution:
    def sortedListToBST(
        self, head: Optional[ListNode]
    ) -> Optional[TreeNode]:

        n = 0
        curr = head

        while curr:
            n += 1
            curr = curr.next

        curr = head

        def build(size):
            nonlocal curr

            if size <= 0:
                return None

            left = build(size // 2)

            root = TreeNode(curr.val)
            curr = curr.next

            root.left = left
            root.right = build(size - size // 2 - 1)

            return root

        return build(n)