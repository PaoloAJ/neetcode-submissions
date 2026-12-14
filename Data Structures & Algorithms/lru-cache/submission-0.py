class Node:
    def __init__(self, key, value):
        self.key, self.val = key, value
        self.prev = self.nxt = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # dummy boundary nodes
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.nxt, self.right.prev = self.right, self.left

    def remove(self, node):
        prev, nxt = node.prev, node.nxt
        prev.nxt, nxt.prev = nxt, prev

    def insert(self, node):
        prev, right = self.right.prev, self.right
        prev.nxt = node
        node.nxt = right
        node.prev = prev
        right.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        # move to most recently used
        self.remove(self.cache[key])
        self.insert(self.cache[key])

        return self.cache[key].val

    # if it exists -> update value
        # else -> add to list (most recently used)

    def put(self, key: int, value: int) -> None:
        node = Node(key, value)
        if key not in self.cache:
            #remove first element if cap is exceeded
            if len(self.cache) >= self.capacity:
                first = self.left.nxt
                self.remove(first)
                self.cache.pop(first.key)
        else:
            self.remove(self.cache[key])
        
        self.cache[key] = node
        self.insert(node)


        


        
