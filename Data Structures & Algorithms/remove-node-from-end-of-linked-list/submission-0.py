# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        k = 0

        while curr:
            k += 1
            curr = curr.next
        
        dummy = ListNode()
        dummy.next = head
        prev = dummy
        for _ in range(k-n):
            prev = prev.next
        
        prev.next = prev.next.next

        return dummy.next
        

        
