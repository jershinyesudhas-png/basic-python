# def fib(n):
#     first=0
#     second=1
#     print(first)
#     print(second)
#     for i in range (1,n-1):
#         next=first+second
#         first=second
#         second=next
#         print (next)
# n=int(input("enter the n :"))
# fib(n)


def fib(n):
    first = 0
    second = 1
    for _ in range(n):
        print(first)
        first, second = second, first + second

n = int(input("Enter the number of terms: "))
fib(n)
