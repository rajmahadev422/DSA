# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp = head
        prev = None
        curr = head
        i = 0
        while curr:
            if i >= n:
                prev = temp
                temp = temp.next
            i += 1
            curr = curr.next
        if prev:
            prev.next = temp.next
            del temp
            return head
        else:
            head = temp.next
            del temp
            return head