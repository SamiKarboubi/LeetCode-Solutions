# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from collections import deque
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        stack = deque([])
        current = head
        while current:
            stack.append(current)
            current = current.next
        
        current = stack.popleft()
        while stack:
            tail = stack.pop()
            current.next = tail
            current = tail
            if stack:
                nxt = stack.popleft()
                current.next = nxt
                current = nxt
        current.next = None

