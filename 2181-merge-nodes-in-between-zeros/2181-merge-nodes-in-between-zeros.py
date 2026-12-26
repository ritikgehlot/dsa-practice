class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        write = head
        curr = head.next
        total = 0

        while curr:
            if curr.val == 0:
                write = write.next
                write.val = total
                total = 0
            else:
                total += curr.val

            curr = curr.next

        write.next = None

        return head.next