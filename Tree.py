from heapq import heapify, heappop, heappush
class TreeNode:

    def __init__(self, char, frequency):
        self.left      = None
        self.right     = None
        self.char      = char
        self.frequency = frequency

    def __lt__(self, other):
       if self.frequency==other.frequency:
         self_char = str(self.char) if self.char is not None else ""
         other_char = str(other.char) if other.char is not None else ""
         return self_char < other_char
       return self.frequency < other.frequency



def codes(RootNode, Prefix="", Dict=None):
    if Dict is None:
        Dict = {}
    if RootNode.char is not None:
       Dict[RootNode.char] = Prefix
     
    if RootNode.left:
       codes(RootNode.left, Prefix + "0", Dict)

    if RootNode.right:
       codes(RootNode.right, Prefix + "1", Dict)
    return Dict

def mapping(freq_map, Nodes=None):
 if Nodes is None:
        Nodes = []
 for keys in freq_map:
     Node = TreeNode(keys, freq_map.get(keys))
     Nodes.append(Node)

 heapify(Nodes)

 while len(Nodes) > 1:

    lchild = heappop(Nodes)
    rchild = heappop(Nodes)
    parent = TreeNode(None, (lchild.frequency + rchild.frequency))
    parent.left = lchild
    parent.right = rchild
    heappush(Nodes, parent)

 Nodes = heappop(Nodes)
 return Nodes