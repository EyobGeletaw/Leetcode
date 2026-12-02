
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        prev=None
        curr=head

        while curr is not None:
            next_Node=curr.next
            curr.next=prev
            prev=curr
            curr=next_Node
        return prev
        