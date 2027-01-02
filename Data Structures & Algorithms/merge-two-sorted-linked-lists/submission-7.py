# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        curr = res

        if not list1:
            return list2
        elif not list2:
            return list1

        while list1 != None and list2 != None:
            if list1.val <= list2.val:
                value = ListNode(list1.val)
                curr.next = value
                curr = curr.next
                list1 = list1.next

            else:
                value = ListNode(list2.val)
                curr.next = value
                curr = curr.next
                list2 = list2.next
        
        res = res.next
            
        
        while list1 != None:
            value = ListNode(list1.val)
            curr.next = value
            curr = curr.next
            list1 = list1.next

        while list2 != None:
            value = ListNode(list2.val)
            curr.next = value
            curr = curr.next
            list2 = list2.next
        
        

        return res
