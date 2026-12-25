# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        prod = 1
        first = 0
        while l1:
            first += prod*l1.val
            l1 = l1.next
            prod *= 10

        prod = 1
        second = 0
        while l2:
            second += prod*l2.val
            l2 = l2.next
            prod *= 10
        
        summ = first + second
        head = ListNode()
        curr = head

        while summ is not None:
            curr.next = ListNode(summ % 10)
            summ //= 10
            if summ == 0: summ = None
            curr = curr.next

        return head.next