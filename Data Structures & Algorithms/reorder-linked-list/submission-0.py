# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        curr = head
        arr = []
        while curr:
            arr.append(curr)
            curr = curr.next
        
        l = 0
        r = len(arr) - 1
       # head = arr[l]
        while l < r:
            arr[l].next = arr[r]
            l += 1
            if l > r:
                break
            arr[r].next = arr[l]
            r -= 1
        
        arr[l].next = None




        