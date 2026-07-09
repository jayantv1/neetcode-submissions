# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast = head
        slow = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        prev = None
        curr = slow.next
        slow.next = None
        # Reverse Array after mid point
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        head2 = prev
        # Merge Lists
        list1 = head
        list2 = head2
        while list2:
            n1 = list1.next
            n2 = list2.next
            list1.next = list2
            list2.next = n1
            list1 = n1
            list2 = n2
        










        
        
        

        