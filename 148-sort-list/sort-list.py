class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:

        # base case: 0 or 1 node is already sorted
        if head is None or head.next is None:
            return head

        # find the middle with slow and fast pointers
        fast = head
        slow = head
        while fast and fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next                # slow ends on the last node of the left half

        right = slow.next                   # the right half starts after the middle
        slow.next = None                    # cut the list into two

        left = self.sortList(head)          # sort each half
        right = self.sortList(right)

        # merge the two sorted halves
        dummy = ListNode(0)
        tail = dummy

        while left and right:
            if left.val <= right.val:
                tail.next = left
                tail = tail.next
                left = left.next
            else:
                tail.next = right
                tail = tail.next
                right = right.next

        if left:                            # attach whatever is left over
            tail.next = left
        elif right:
            tail.next = right

        return dummy.next