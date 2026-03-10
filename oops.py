class Car():
    car_num = 0
    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
        Car.car_num += 1

    def get_brand(self):
        return self.__brand

    def full_name(self):
        print(f"{self.brand} {self.model}")

    def fuel_type(self):
        return "Petrol, Diesel"


#INHERITANCE
class Electric_car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
    
    def fuel_type(self):
        return "Electric Charge"
    
# print(Electric_car("Mahindra", "XUV3XO", "75kWH"))
print(Electric_car.fuel_type)



car1 = Car("Ford", "Endeavour")
x = car1.fuel_type()
print(x)

car2 = Car("Tata", "Safari")
y = car2.get_brand()
print(y)

car3 = Car("Volkswagen", "Polo-GT")
z = car3
print(z)


print(Car.car_num)
