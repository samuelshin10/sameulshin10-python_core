
#ch01ex1_pointy.py


class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __str__(self):
        return(f'({self.x},{self.y})')

    def get_point(self):
        return (self.x,self.y)

p1 = Point(3,5)
print(p1)
p2= Point(1,2)
print(p2)


print(f'p1: {p1},{p1.x},{p1.y}')
print(f'p2: {p2},{p2.x},{p2.y}')

#p1.show_point()
#p2.show_point()

print(f'p1:{p1.get_point()}') #(x,y)
print(f'p2:{p2.get_point()}')
