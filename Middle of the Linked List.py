class Linked_List:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# two passes
'''def middle(head): 
    n = 0
    cur = head
    while cur:
        n += 1
        cur = cur.next
    cur = head
    for n in range(0, n//2):
        cur = cur.next
    print(cur.val)
'''

#one pass
def middle(head):
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    print(slow.val)

head = Linked_List(1)
head.next = Linked_List(2)
head.next.next = Linked_List(3)
head.next.next.next = Linked_List(4)
head.next.next.next.next = Linked_List(5)

middle(head)