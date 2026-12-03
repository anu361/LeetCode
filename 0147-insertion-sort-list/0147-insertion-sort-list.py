class Solution:
    def insertionSortList(self, head):
        dummy = ListNode(0)

        while head:
            curr = head
            head = head.next

            prev = dummy

            while prev.next and prev.next.val < curr.val:
                prev = prev.next

            curr.next = prev.next
            prev.next = curr

        return dummy.next