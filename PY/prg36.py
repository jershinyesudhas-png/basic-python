# class Car:
#     def __init__(self, name, speed):
#         self.name = name
#         self.speed = speed

#     def accelerate(self):
#         self.speed += 10

#     def brake(self):
#         self.speed -= 10
#         if self.speed < 0:
#             self.speed = 0

# car1 = Car("honda", 0)
# car1.accelerate()
# car1.accelerate()
# print(car1.speed)  # Output: 20



class car:
    def __init__(self,name , speed):
        self.name=name
        self.speed=speed

    def accelerate(self):
        self.speed +=10
    def brake(self):
        self. brake-=10
        # if self.speed<0:
        #     self.speed=0

car1=car("honda" , 0)
car2=car("audi" , 0)
car1.accelerate()
print(f"honda : {car1.name} ,speed {car1.speed}")
car2.accelerate()
print(f"audi : {car2.name},speed{car2.speed}")


