# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        hashmap = {}

        ptr = head

        while ptr:
            if hashmap.get(ptr):
                return True
            hashmap[ptr] = 1
            ptr = ptr.next

        return False
        