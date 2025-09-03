# empty_dict = {}

# #Dictioanry with initial value
# my_dict = {
#     "name" : "Alice",
#     "age"  : 30,
#     "city" : "New York"
# }

# print (my_dict.get("address",1))

# #Dictionary with mixed key types
# mixed_dict = {
#      1   : "one",
#     "2" : "two",
#     (1,2): "tuple"    
# }

# my_dict["age"]=31
# my_dict["gender"]="female"
# print (my_dict.get("age",1))

# ##-----------delete dictionary-------------#
# del my_dict["city"]
# my_dict.pop ("age")

# for x in my_dict:
#     print(x) # print(my_dict[x])

# for x in my_dict.keys(): #keys ko lagi
#     print(x)

# for x in my_dict.values(): # values matra ko lagi
#     print(x)

# for k,v in my_dict.items(): #for both keys and values ko lagi
#     print(k)
#     print(v)

# my_dict.clear()

student = {
    'details' : {
        'name' : 'Alice',
        'age' : 20,
    },
    'grades' : {
        'math' : 90,
        'history' : 85,
        'science' : 95,
    },
    'contact' : {

        'email' : 'alice@example.com',
        'phone' : '123-456-789'
    }

}

student['age'] =21
y = student['grades']
student['contact']['address']= '123 Main Srt'
z = student['details']
t = student['contact']

for k,v in z.items():
    print(k,v)

sum = 0
for k,v in y.items():
    sum = sum + v
    print(k,v)
print("Total marks ", sum)

for k,v in t.items():
    print(k,v)

