#ch02ex1_Point.py


class Point:
    def __init__(self,x,y):
        self.x = x
        self.y =y

    def __str__(self):
        return f'Point({self.x},{self.y})'
    


class Point3D(Point):#클래스명(클래스) ---> 클래스를 상속받아 생성
    def __init__(self,x,y,z):
        super().__init__(x,y)
        self.z = z

    def __str__(self):
        return f'Point3D( {self.x } , {self.y } , {self.z} )'

p1 = Point(3,5)
print(p1)

p2 = Point3D(1,2,3)
print(p2)
