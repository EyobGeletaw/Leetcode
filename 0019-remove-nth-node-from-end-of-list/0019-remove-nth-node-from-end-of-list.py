# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """

        dummy=ListNode(0)
        dummy.next=head
        current=dummy
        for i in range(n):
            current=current.next
        starting=dummy
        while current.next is not None:
            current=current.next
            starting=starting.next
        starting.next=starting.next.next
        return dummy.next







        counter=0
        current=head
        while counter!= n:
            current=current.next
            counter+=1
        starting=head
        while current.next is none:
            current=current.next
            starting=starting.next
        return starting
