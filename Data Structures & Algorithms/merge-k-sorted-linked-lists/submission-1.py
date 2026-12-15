# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        h = list()

        for l in lists:
            cur_node = l
            while cur_node:
                heapq.heappush(h, cur_node.val)
                cur_node = cur_node.next
        if not h:
            # empty
            return
        final = ListNode(heapq.heappop(h))
        cur = final
        while h:
            cur.next = ListNode(heapq.heappop(h))
            cur = cur.next
        return final


