# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #l1 and l2
        curr_l1 = l1
        curr_l2 = l2
        str1, str2 = '', ''
        while curr_l1:
            str1  += str(curr_l1.val)
            curr_l1 = curr_l1.next
        
        while curr_l2:
            str2  += str(curr_l2.val)
            curr_l2 = curr_l2.next
        
        num = int(str1[::-1]) + int(str2[::-1])
        j = 0
        digits = [int(d) for d in str(num)]
        numList = [0] * len(digits)
        for i in range(len(digits) - 1, -1, -1):
            numList[i] = digits[j]
            j += 1
        print(numList)

        node = ListNode(numList[0])
        node.next = None
        prev = node
        for i in range(1, len(numList)):
            node1 = ListNode(numList[i])
            prev.next = node1
            prev = node1
        
        return node
            
            

            
        