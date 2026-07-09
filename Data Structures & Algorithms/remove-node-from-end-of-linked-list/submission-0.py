# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev = None
        curr = head
        next_node = None
        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        head2 = prev
        previous = None
        current = head2
        counter = 0
        while current:
            counter += 1
            if counter == n:
                if previous is None:
                    head2 = current.next
                else:
                    previous.next = current.next
                break
            previous = current
            current = current.next
        head3 = head2
        before = None
        cr = head3
        nxt = None
        while cr is not None:
            nxt = cr.next
            cr.next = before
            before = cr
            cr = nxt
        return before

            
        