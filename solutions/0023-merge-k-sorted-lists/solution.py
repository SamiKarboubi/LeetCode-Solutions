# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        compteur = 0
        heap = []
        dummy = ListNode()
        for head in lists:
            compteur += 1
            if head:
                heapq.heappush(heap,(head.val,compteur,head))
        last_node = dummy
        while heap:
            compteur += 1
            _, _ , head = heapq.heappop(heap)
            if head.next is not None:
                next_node = head.next
                heapq.heappush(heap,(next_node.val,compteur,next_node))
            last_node.next = head
            last_node = head
        return dummy.next
