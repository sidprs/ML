import random
import uuid
from enum import Enum
from functools import reduce 
import operator as op 
ops = Enum("ops", [
    "ADD",
    "MULT",
    "DOT"
])


class Vector(object):
    def __init__(self, x=0,y=0,z=0):
        self.x, self.y, self.z = x,y,z
        # intializing 
        
        def setx(self, x): self._x = float(x)
        def sety(self, x): self._y = float(y)
        def setz(self, x): self._z = float(z)

        x = property(lambda self: float(self._x), setx)
        y = property(lambda self: float(self._y), sety)
        z = property(lambda self: float(self._z), setz)

class Tensor(object):
    def __init__(self, size=1, data=None, tree =[]):
        self.size = size
        self.tree = tree.copy()          # avoid destroying 
        self.id = str(uuid.uuid4())[:8]  # first 8 chars of UUID
        if data: 
            assert(size == len(data)) # unit test
            self.data = data
        else:
            self.data = [random.uniform(-1, 1) for _ in range(size)] 


    def __str__(self):
        return f"[TENSOR {self.id} [SIZE={self.size}] || [DATA={self.data}] [str]"

    def __repr__(self):
        return f"[TENSOR {self.id} [SIZE={self.size}] || [DATA={self.data}] [repr]"
    
    def __add__(self, tensor):
        assert(self.size == tensor.size)
        return Tensor( 
              self.size, 
              data = [x + y for (x, y) in zip(self.data, tensor.data)],
              tree = [ops.ADD, self, tensor]      
        )
    def __mul__(self, tensor):
        assert(self.size == tensor.size)
        return Tensor( 
              self.size, 
              data = [x * y for (x, y) in zip(self.data, tensor.data)],
              tree = [ops.MULT, self, tensor]      
        )
    def dot(self, tensor):
        acc = reduce(op.add, (self * tensor).data)
        assert(self.size == tensor.size)
        return Tensor( 
              1,  # is scalar
              data = [acc],
              tree = [ops.DOT, self, tensor]      
        ) 

class Tree(object):
    def dfs(self,tensor, depth=0):
        print(" " * depth, end=" ")
        if not tensor.tree:
            print("[LEAF]", tensor.id)
        else:
            print(tensor.tree[0])
            self.dfs(tensor.tree[1], depth + 1)
            self.dfs(tensor.tree[2], depth + 1)



a = Tensor(3, [1,2,3])
b = Tensor(3, [5,6,7])
d = a.dot(b)
lol = Tree()
lol.dfs(d)
print(d)
print(a * b)
