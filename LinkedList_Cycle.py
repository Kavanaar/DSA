class Linked_List:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def print_LL(head):
    cur = head
    while cur:
        print(cur.val, end="->")
        cur = cur.next
    print(None)

def hasCycle(head):
    count = 0
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        count+=1
        if slow == fast:
            print("loop = " ,count)
            return True
    return False

head = Linked_List(3)
head.next = Linked_List(2)
head.next.next = Linked_List(0)
head.next.next.next = Linked_List(-4)
head.next.next.next.next = head.next

res = hasCycle(head)
print(res)