# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return None
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        
        if list1.val <= list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next

        cur = head

        cur_l1 = list1
        cur_l2 = list2

        while cur_l1 is not None and cur_l2 is not None:
            if cur_l1.val <= cur_l2.val:
                cur.next = cur_l1
                cur_l1 = cur_l1.next
            else:
                cur.next = cur_l2
                cur_l2 = cur_l2.next

            cur = cur.next

        if cur_l1 is not None:
            cur.next = cur_l1
        else:
            cur.next = cur_l2

        return head
            