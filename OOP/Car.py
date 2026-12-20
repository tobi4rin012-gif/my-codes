class car:

    def __init__(self,model,brand):
        self.model = model
        self.brand = brand
        self.speed = 0

    def accelerate(self):
        self.speed += 10
        print("The car is accelerating.")
        print("Current speed:", self.speed)

    def brake(self):
        self.speed -= 10

        if self.speed < 0:
            self.speed = 0

        print("The car is braking.")
        print("Current speed:", self.speed, "km/h")

model = input("Enter car model: ")
brand = input("Enter car brand: ")

my_car = car(model, brand)
my_car.accelerate()
my_car.accelerate()
my_car.brake()

