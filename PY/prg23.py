# for i in range(1, 101,1):
#     print(i)


def sequence_generator(start, stop, step=1):
    count=0
    for i in range(start, stop, step):
       count+=1
    print(count)
sequence_generator(2, 1001,4)


