pi= 3.14
def area_rec(l,w):
    return l*w

class Square:
    def __init__(self, side):
        self.side= side
    def area(self):
        return self.side**2
    def perimeter(self):
        return self.side*4