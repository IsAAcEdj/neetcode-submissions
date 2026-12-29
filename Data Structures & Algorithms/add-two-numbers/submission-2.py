# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        n1 = n2 = 0
        m = 1
        res = ListNode(0)
    
        cur1, cur2 = l1, l2

        while cur1:
            n1 += int(cur1.val * m)
            m *= 10
            cur1 = cur1.next
        m = 1
        while cur2:
            n2 += int(cur2.val * m)
            m *= 10
            cur2 = cur2.next
        

        n1 += n2
        cur3 = res

        while n1 > 0:
            g = n1 % 10
            cur3.next = ListNode(g)
            n1 = n1 // 10
            cur3 = cur3.next
            
        if res.next:
            return res.next
        return res