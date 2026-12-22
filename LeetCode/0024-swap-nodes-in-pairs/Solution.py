# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next and prev.next.next:
            first = prev.next
            second = first.next

            first.next = second.next   # 1 -> 3
            second.next = first        # 2 -> 1
            prev.next = second         # prev -> 2

            prev = first               # move to the end of the swapped pair

        return dummy.next