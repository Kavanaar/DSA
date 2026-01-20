class Linked_List:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def modifiedList(nums, head):
        to_remove = set(nums)
        dummy = Linked_List(0)
        dummy.next = head
        prev, curr = dummy, head

        while curr:
            if curr.val in to_remove:
                prev.next = curr.next
            else:
                prev = curr
            curr = curr.next

        return dummy.next

head = Linked_List(1)
head.next = Linked_List(2)
head.next.next = Linked_List(3)
head.next.next.next = Linked_List(4)
head.next.next.next.next = Linked_List(5)
nums = [1,2,3]

modifiedList(nums, head)