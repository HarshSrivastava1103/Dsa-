# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        stk = []

        curr = head
        while curr:
            stk.append(curr)
            curr = curr.next

        if not stk:
            return None

        q = stk[-1]

        while len(stk)>1:
            x = stk.pop()
            x.next = stk[-1]
        
        stk.pop().next = None
        
        return q