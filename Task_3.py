class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def front(self):
        if not self.is_empty():
            return self.items[0]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print(self.items)


# Demo
queue = Queue()
queue.enqueue(100)
queue.enqueue(200)
queue.enqueue(300)
print("Queue after enqueue:")
queue.display()
print("Front element:", queue.front())
print("Dequeued element:", queue.dequeue())
print("Queue after dequeue:")
queue.display()
