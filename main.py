class PriorityQueue:
    def __init__(self):
        self.queue = []

    def insert(self, item, priority):
        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])

    def delete(self):
        return self.queue.pop(0)

    def peek(self):
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

class Heap:
    def __init__(self):
        self.heap = []

    def insert(self, item):
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1)

    def delete(self):
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        return root

    def peek(self):
        return self.heap[0]

    def is_empty(self):
        return len(self.heap) == 0

    def size(self):
        return len(self.heap)

    def _heapify_up(self, index):
        parent_index = (index - 1) // 2
        if index <= 0:
            return
        if self.heap[parent_index] > self.heap[index]:
            self._swap(parent_index, index)
            self._heapify_up(parent_index)

    def _heapify_down(self, index):
        left_child_index = 2 * index + 1
        right_child_index = 2 * index + 2
        smallest = index
        if len(self.heap) > left_child_index and self.heap[left_child_index] < self.heap[smallest]:
            smallest = left_child_index
        if len(self.heap) > right_child_index and self.heap[right_child_index] < self.heap[smallest]:
            smallest = right_child_index
        if smallest != index:
            self._swap(smallest, index)
            self._heapify_down(smallest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

def main():
    pq = PriorityQueue()
    pq.insert('task1', 3)
    pq.insert('task2', 1)
    pq.insert('task3', 2)
    print(pq.delete())
    print(pq.delete())
    print(pq.delete())

    h = Heap()
    h.insert(5)
    h.insert(3)
    h.insert(8)
    h.insert(1)
    print(h.delete())
    print(h.delete())
    print(h.delete())
    print(h.delete())

main()