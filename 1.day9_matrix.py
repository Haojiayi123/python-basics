class Matrix:
    def __init__(self, data):
        self.data = data
    def elem(self, r, c):
        return self.data[r][c]
m = Matrix([[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]])
print(m.elem(1, 2))    # 应得 6
print(m.elem(0, 0))    # 应得 1