"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        '''
        - given undirected connected grpah
        - output: head of deep copy of graph

        plan:
        - use dfs to iterate through the graph
        - the head node will be returned last (natural recursive behavior)
        - create dict to store seen nodes, return stores node.val
        '''
        old_to_copy = {}
        # dfs approach
        # def dfs(node):
        #     if node in old_to_copy:
        #         return old_to_copy[node]

        #     copy = Node(node.val)
        #     old_to_copy[node] = copy

        #     for neighbor in node.neighbors:
        #         copy.neighbors.append(dfs(neighbor))

        #     return copy

        # return dfs(node) if node else None

        # bfs approach
        if not node:
            return None
        queue = deque()
        old_to_copy[node] = Node(node.val)
        queue.append(node)
        while queue:
            current = queue.popleft()
            for neighbor in current.neighbors:
                if neighbor not in old_to_copy:
                    old_to_copy[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                old_to_copy[current].neighbors.append(old_to_copy[neighbor])

        return old_to_copy[node]