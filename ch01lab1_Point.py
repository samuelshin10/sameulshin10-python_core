#ch01lab1_Point3D.py

class Point():
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return(f'{self.x},{self.y},{self.z}')
        
    def get_point(self):
        return self.x,self.y,self.z


p1=Point(1,2,3)
print(p1)
p2=Point(4,5,6)
print(p2)
