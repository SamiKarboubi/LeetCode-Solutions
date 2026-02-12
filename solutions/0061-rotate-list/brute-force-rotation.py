# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        if not head or not head.next:
            return head
        compteur = 0
        current = head
        l = 0
        while current:
            current = current.next
            l += 1
        k = k%l
        for _ in range(k):
            current = head
            while current.next:
                if not current.next.next:
                    n = current.next
                    current.next = None
                    current = n
                else:
                    current = current.next
            current.next = head
            head = current
        return head
