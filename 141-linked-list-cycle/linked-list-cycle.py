# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        dup = set()
        while curr:
            if curr not in dup:
                dup.add(curr)
            else:
                return True
            
            curr = curr.next
            
        return False