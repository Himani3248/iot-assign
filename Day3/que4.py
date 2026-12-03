#4) Replace single element ‘b’ in given list [’a’, ’b’, ’c’, ’d’, ’e’] with [1, 2, 3].

my_list = ['a','b','c','d','e']

index = my_list.index('b')
my_list[index] = [1,2,3]

print(my_list)
