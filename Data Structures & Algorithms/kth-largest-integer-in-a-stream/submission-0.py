class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = [] # min-heap
        self.k = k
        for num in nums:
            self.add(num)
        while len(self.heap) > k:
            self.pop()

    def add(self, val: int) -> int:
        self.heap.append(val)
        self.bubble_up(len(self.heap) - 1)

        if len(self.heap) > self.k:
            self.pop()

        return self.heap[0]
    
    def bubble_up(self, index):
        parent = (len(self.heap) - 1) // 2
        while index > 0 and self.heap[index] < self.heap[parent]:
            self.swap(index, parent)
            index = parent
            parent = (index - 1) // 2
    
    def pop(self):
        if not self.heap:
            return None

        self.swap(0, len(self.heap) - 1)

        min_val = self.heap.pop()

        if self.heap:  
            self.sink_down(0)

        return min_val

    def sink_down(self, index):
        smallest = index
        left_child = 2 * index + 1
        right_child = 2 * index + 2
        size = len(self.heap)

        if left_child < size and self.heap[left_child] < self.heap[smallest]:
            smallest = left_child

        if right_child < size and self.heap[right_child] < self.heap[smallest]:
            smallest = right_child

        if smallest != index:
            self.swap(index, smallest)
            self.sink_down(smallest)
        
    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
    
