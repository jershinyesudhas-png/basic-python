# set={1,45,2,67,34}
# print(set)
# print(len(set))
# print(min(set))
# print(max(set))
# print(sorted(set))
# print(sum(set))
# print(type(set))
# print(list(set))
# print(tuple(set))


def twoSum(num,target) :
        l=len(num)
        for i in range(l):
            for j in range (i+1, l):
                if num[i]+num[j]==target:
                    return[i,j]
list=[1,2,3,4,5]
target=7
print(twoSum(list,target))  