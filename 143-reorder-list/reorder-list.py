# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        s , f = head, head 

        while f and f.next:
            s = s.next
            f = f.next.next
        
        prev ,curr = None, s.next
        s.next = None

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        start, end = head, prev

        while start and end:
            tmp1 = start.next
            tmp2 = end.next

            start.next = end
            end.next = tmp1

            start = tmp1 
            end = tmp2


