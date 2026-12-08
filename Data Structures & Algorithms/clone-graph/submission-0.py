"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        shadow = dict()
        dfs = [node]
        shadow[node.val] = Node(node.val)
        while dfs:
            n = dfs.pop()
            ns = shadow[n.val]
            for nn in n.neighbors:
                if nn.val not in shadow:
                    shadow[nn.val] = Node(nn.val)
                    dfs.append(nn)
                ns.neighbors.append(shadow[nn.val])
            


        return shadow[node.val]