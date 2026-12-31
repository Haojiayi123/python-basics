class Matrix:
    def __init__(self, data):
        self.data = data
    def elem(self, r, c):
        if r >= len(self.data) or c >= len(self.data[0]):
            raise IndexError("Index out of range")
        return self.data[r][c]

    def show(self):
        for row in self.data:
            for num in row:
                print(num, end=" ")
            print()

    def add(self, other): 
        row = []   
        ma = []
        if len(self.data) != len(other.data) or len(self.data[0]) != len(other.data[0]):
            raise ValueError("Matrix dimensions do not match")
        for row1, row2 in zip(self.data, other.data):
            for l1, l2 in zip(row1, row2):
                row.append(l1 + l2)
            ma.append(row)
            row = []
        return Matrix(ma)

    def mul(self, other):
        row = []
        ma = []
        num = 0
        if len(self.data[0]) != len(other.data):
            raise ValueError("Matrix dimensions do not match")
        new_other = list(zip(*other.data))        
        for row1 in self.data:
            for row2 in new_other:
                for l1, l2 in zip(row1, row2):
                    num += l1 * l2
                row.append(num)
                num = 0
            ma.append(row)
            row = []
        return Matrix(ma)
            
            
            
        
            
        
        
m = Matrix([[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]])
n = Matrix([[1, 3, 5],
            [2, 4, 6],
            [7, 8, 9]])
t = m.add(n)
m.show()
t.show()

print(m.elem(1, 2))    
print(m.elem(0, 0))   
try:
    print(m.elem(3, 4))
except IndexError as e:
    print(e)

m1 = Matrix([[1, 2, 3],
             [4, 5, 6]])
m2 = Matrix([[1, 3, 5, 2],
             [2, 4, 6, 1],
             [7, 8, 9, 1]])
print('\n\n\n\n')
m3 = m1.mul(m2)
m3.show()
