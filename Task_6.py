class LinkedListExtended(LinkedList):
    def count_nodes(self):
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count

    def find_middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data if slow else None

    def reverse_list(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev


# Demo
ll_ext = LinkedListExtended()
ll_ext.insert_at_end(10)
ll_ext.insert_at_end(20)
ll_ext.insert_at_end(30)
ll_ext.insert_at_end(40)
print("Number of nodes:", ll_ext.count_nodes())
print("Middle element:", ll_ext.find_middle())
ll_ext.reverse_list()
print("Reversed list:")
ll_ext.display()
