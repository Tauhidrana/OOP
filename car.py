class Car:
    total_car = 0;

    
    def __init__(self,brand,model):
        self.__brand = brand
        self.__model = model
        Car.total_car+=1
    # Private
    def get_brand(self):
        return self.__brand + "!"
    
    def full_name(self):
        return f"{self.__brand} {self.__model}"
    
    def fuel_type(self):
        return "Petrol or diesel"
    
    @staticmethod
    def general_discribtion():
        return "car means trasport"
    
    @property
    def model(self):
        return self.__model
    
    


# Inheritance
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand,model)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        self.battery_size = battery_size
        
        
        
        
        
        
    def fuel_type(self):
        return "Electric Charge"





# my_tesla = ElectricCar("tesla","Model S", "85KWH")

# print(isinstance(my_tesla,Car))
# print(isinstance(my_tesla,ElectricCar))



class Battery:
    def battery_info(self):
        return "This is battery"
     

class Engine:
    def engine_info(self):
        return "This os Engine"
    

class ElecticCar2(Battery,Engine,Car):
    pass

my_new_tesla = ElecticCar2("tesla","Model S")


print(my_new_tesla.engine_info())
print(my_new_tesla.battery_info())

# print(my_tesla.model)
# print(my_tesla.__brand)
# print(my_tesla.get_brand())

# print(my_tesla.fuel_type())

# safari = Car("Tata","safari")

# SafariThree = Car("Tata","Nexon")

# print(Car.total_car)

# # print(safari.general_discribtion())
# print(Car.general_discribtion())


# print(safari.total_car)

# my_car=Car("Toyota","Corolla")
# my_car.model = "City"

# print(my_car.brand) 
# print(my_car.model)

# print(my_car.model())

# print(my_car.full_name())


# my_new_car = Car("Tata","Safari")
# print(my_new_car.model)


