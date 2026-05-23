list1=[6,2,3,4,2,1,5,6,1]
my_set=set(list1)
print(my_set)
# print(my_set[5]) error due to sets r unordered
if 4 in my_set:
    print("Yes")
else:
    print("No")

my_set.add("7")
print(my_set)

my_set.add(7)
print(my_set)

my_set.discard(8)
print(my_set)

set1={11,12,13,14,15,16,17,11,12}
set2={11,12,15,17,18,19,20}

print(set1 | set2)
print(set1 & set2)

print(set1 - set2)
print(set2 - set1)

print(set1 ^ set2)