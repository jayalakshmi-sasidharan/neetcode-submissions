"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldNew = defaultdict(Node)

        def dfs(node):
            if node in oldNew:
                return oldNew[node]
            newNode = Node(node.val)
            oldNew[node] = newNode
            for n in node.neighbors:
                newNode.neighbors.append(dfs(n))
            return newNode
        return dfs(node) if node else None

        