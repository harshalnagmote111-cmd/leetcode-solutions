# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next or k == 0:
            return head

        # find the length and the tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        k %= length
        if k == 0:
            return head

        tail.next = head                      # make the list circular

        new_tail = head
        for _ in range(length - k - 1):       # walk to the node before the new head
            new_tail = new_tail.next

        new_head = new_tail.next
        new_tail.next = None                  # break the circle

        return new_head 