class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:

        def reverse(node):
            prev = None

            while node:
                nxt = node.next
                node.next = prev
                prev = node
                node = nxt

            return prev

        head = reverse(head)
        curr = head

        while curr and curr.next:
            if curr.next.val < curr.val:
                curr.next = curr.next.next
            else:
                curr = curr.next

        return reverse(head)