# class box:
   
#     def initialize(current,len,wid,hit):
#         current.len=len
#         current.wid=wid
#         current.hit=hit
# b1=box()
# b1.initialize(10,20,30)
# print(f"volume is :{b1.len*b1.wid*b1.hit}")


# class box1:
#     len=0
#     wid=0
#     hit=0
# b1=box1()
# b1.len=9
# b1.wid=6
# b1.hit=5
# print(f"volume is :{b1.len*b1.wid*b1.hit}")


# class box:
   
#     def __init__(current,len,wid,hit):
#         current.len=len
#         current.wid=wid
#         current.hit=hit
# b1=box(10,20,30)
# print(f"volume is :{b1.len*b1.wid*b1.hit}")


# b1.weight=299
# print(b1.weight)class box:
class box():  
    def __init__(current,len,wid,hit):
        current.len=len
        current.wid=wid
        current.hit=hit
        print("new objct is creating")
    def volume(current):
        return current .len*current.wid*current.hit
    
b1=box(10,20,60)
print(f"volume is :{b1.volume()}")

for i in range (99999):
    box(1,2,3)