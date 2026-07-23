# def prime(num):
#     if num<1:
#         return False
#     for i in range (2,0):
#         if num%i==0:
#             return False
#     else:
#         return True
# print(prime(8))    






n = int(input("enter a no to check : "))

for i in range(2, n):
   if n%i == 0:
        print("input is not a prime")
        break




































