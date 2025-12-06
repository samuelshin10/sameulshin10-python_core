#ch02lab1_Color Point3D.py

class Point3D:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return f'Point3D({self.x},{self.y},{self.z})'
    

class ColorPoint3D(Point3D):
    def __init__(self,x,y,z,c):
        super().__init__(x,y,z)
        self.c = c

    def __str__(self):
        return f'ColorPoint3D({self.x},{self.y},{self.z},{self.c})'
p1 = ColorPoint3D(1, 2, 3, "red")
print(p1)
