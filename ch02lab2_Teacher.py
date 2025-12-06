#ch02lab2_Teacher


class Person:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender =gender

    def __str__(self):
        return f"{self.name}({self.gender},{self.age}세)"



class Teacher(Person):
    def __init__(self,name,age,gender,subject,career):
        super().__init__(name,age,gender)
        self.subject = subject
        self.career = career

    def __str__(self):
        return f'{self.name}({self.gender},{self.age}세) 담당과목:{self.subject} 경력:{self.career}'
    







t1 = Teacher("박민재", 45, "남", "Python", 15)
t2 = Teacher("최은지", 39, "여", "디자인", 10)

print(t1)
print(t2)
