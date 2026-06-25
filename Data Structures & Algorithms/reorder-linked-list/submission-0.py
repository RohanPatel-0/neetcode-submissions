# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        slow = head
        fast = head.next


        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # slow is now right before the half way node
        # want to build a LL by adding to the front so as to reverse the order

        cur = slow.next
        prev = slow.next = None

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        first, second = head, prev
        while second:
            tmp = first.next
            tmp2 = second.next
            first.next = second
            second.next = tmp
            first = tmp
            second = tmp2
    
        

        