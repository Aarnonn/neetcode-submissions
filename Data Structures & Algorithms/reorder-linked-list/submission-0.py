# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # reverse the linked list

        slow = head
        fast = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        
        
        l2 = slow.next
        slow.next = None
        l1 = head

        prev = None

        while l2 is not None:
            temp = l2.next
            l2.next = prev

            prev = l2
            l2 = temp

        l2 = prev
        
        while l1 is not None and l2 is not None:
            temp1 = l1.next
            temp2 = l2.next
            l1.next = l2
            l2.next = temp1

            l2 = temp2
            l1 = temp1