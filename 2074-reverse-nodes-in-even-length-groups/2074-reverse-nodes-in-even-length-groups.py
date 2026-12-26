class Solution:
    def reverseEvenLengthGroups(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        curr = head
        size = 1

        while curr:
            count = 0
            end = curr

            while end and count < size:
                end = end.next
                count += 1

            if count % 2 == 0:
                node = curr
                rev = end

                for _ in range(count):
                    nxt = node.next
                    node.next = rev
                    rev = node
                    node = nxt

                prev.next = rev
                prev = curr

            else:
                for _ in range(count):
                    prev = prev.next

            curr = end
            size += 1

        return dummy.next