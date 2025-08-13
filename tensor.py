import random
import uuid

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
    def __init__(self, size=1, data=None):
        self.size = size
        self.id = str(uuid.uuid4())[:8]  # first 8 chars of UUID
        if data: 
            assert(size == len(data)) # unit test
            self.data = data
        else:
            self.data = [random.uniform(-1, 1) for _ in range(size)] 


    def __str__(self):
        return f"[TENSOR {self.id} [SIZE = {self.size}] || [DATA = {self.data}]"

    def __repr__(self):
        return f"Tensor(size={self.size})"
    
    def __add__(self, tensor):
        assert(self.size == tensor.size)
        return Tensor( self.size, data = [x + y for (x, y) in zip(self.data, tensor.data)])
    def __mul__(self, tensor):
         assert(self.size == tensor.size)
         return Tensor( self.size , data = [x * y for (x, y) in zip(self.data, tensor.data)])


a = Tensor(3, [1,2,3])
b = Tensor(3, [5,6,7])
print(a)
print(b)
print(a * b)
