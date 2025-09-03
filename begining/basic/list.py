# # # # animals = ["frog","cat","ant","zoo","duck"]

# # # # animals.sort()
# # # # print(animals)

# # # # sorted_animals= sorted(animals)
# # # # print (sorted_animals)

# # # list1=[1,2,3,4,5] #0001
# # # list2 = list1 # 0001 same memory location dinxa so tesailae dubai ma 6 add hunxa
# # # print ("List1 :", list1)
# # # print ("List2 :", list2)
# # # list2.append(6)
# # # print("after append into list2 is ",list2)
# # # print("after append into list2 the list1 is ",list1)
# # # list2 = list1.copy() # esto garesi memory location jandaina just value matra janxa
# # # list1.append(7)
# # # print (list2)
# # # print (list1)

# # #list comprehension

# # # fruits = ["apple","banana","cherry","pine","kiwi"]
# # # new_fruits= []
# # # for x in fruits:
# # #     if "a" in x:
# # #         new_fruits.append(x)
# # # print("New fruits ",new_fruits)

# # # #using list comprehension
# # # new_fruits = [x for x in fruits if "a" in x]
# # # print("New fruits using list comprehension ",new_fruits)

# # numbers = [1,2,3,4,5,6]
# # new_list = []
# # for x in numbers:
# #     if x%2 ==0:
# #         new_list.append("even")

# #     else:
# #         new_list.append("odd")
    
# # print("New list ",new_list)

# # #Using list comprehension

# # new_list = ["even" if x%2==0 else "odd" for x in numbers]
# # print("New list using list comprehension ",new_list)

# numbers = [1,2,3,4,5] 
# new_list = []
# for x in numbers:
#     new_list.append(x**2)
# print(new_list)

# #Using list comprehension
# new_list = [x**2 for x in numbers]
# print("New list using list comprehension ",new_list)

# fruits = ["kiwi","cherry","banana","apple","orange"]
# new_fruits = sorted(fruits)
# print(new_fruits)

# fruits = ["kiwi","cherry","banana","apple","orange"]
# new_list = [x.upper() for x in fruits]
# print(new_list)

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]    
]

total_sum = sum(sum(row) for row in matrix)
print("Sum of all values in matrix:", total_sum)