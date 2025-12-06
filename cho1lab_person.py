#cho1lab1_Person.py

class Person:
    def __init__(self,n,a,g,b):
        self.n = n
        self.a = a
        self.g = g
        self.b = b
        
    def __str__(self):
        return (f'{self.n}({self.a},{self.g},{self.b})')
        




p1 = Person("홍길동", 25, "남", "2000-05-01")
p2 = Person("김영희", 22, "여", "2003-08-17")
print(p1)

print(p2)
