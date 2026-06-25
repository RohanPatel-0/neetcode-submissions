# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head:
            return
        new_list = ListNode(head.val, None)

        pointer = new_list
        head = head.next
        while head:
            temp = ListNode(head.val, None)
            temp.next = pointer
            pointer = temp
            head = head.next

        return pointer
               