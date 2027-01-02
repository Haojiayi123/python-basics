from __future__ import annotations

class Vector:
    def __init__(self, data : list) -> None:
        self.data = data        
    def add(self, other : Vector) -> Vector:
        
        if len(self.data) != len(other.data):
            raise ValueError("Vectors must be of same length")
        add_list = []
        for a, b in zip(self.data, other.data):
            add_list.append(a + b)
        return Vector(add_list)
    def dot(self, other : Vector) -> float:
        if len(self.data) != len(other.data):
            raise ValueError("Vectors must be of same length")
        dot_num = 0
        for a, b in zip(self.data, other.data):
            dot_num += a * b
        return dot_num
v1 = Vector([1, 2, 3])
print(v1.data)
v2 = Vector([4, 5, 6])
print(v2.data)
v3 = v1.add(v2)
print(v3.data)
v4 = v1.dot(v2)
print(v4)