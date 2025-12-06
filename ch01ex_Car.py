# ch01ex4_Car.py

class Car:
    def __init__(self,model,gear,color,max_speed):
        self.model = model
        self.gear = gear
        self.color = color
        self.max_speed =max_speed
    def info (self):
        print(f'{self.model},{self.gear},{self.color},최고속도:{self.max_speed}')







car1 = Car("Sonata", "자동", "빨강", 200)
car2 = Car("Avante", "수동", "파랑", 180)

car1.info()
car2.info()
