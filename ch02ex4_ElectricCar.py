# ch02ex4_ElectricCar.py


class Car:
    def __init__(self,model,gear,color,max_speed):
        self.model = model
        self.gear = gear
        self.color = color
        self.max_speed = max_speed

    def info(self):
        print(f'{self.color}색 {self.model} ({self.gear}) - 최고속도 {self.max_speed}km/h')


class ElectricCar(Car):
    def __init__(self,model,gear,color,max_speed,battery):
        super().__init__(model,gear,color,max_speed)
        self.battery = battery

    def  info(self):
        print(f'{self.color}색 {self.model}전기차 -배터리{self.battery}kWh ,최고속도 {self.max_speed}')


car1 = ElectricCar("IONIQ5", "자동", "화이트", 185, 77)
car2 = ElectricCar("EV6", "자동", "블루", 190, 80)

car1.info()
car2.info()    
