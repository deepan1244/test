# PARAMETERS

# type 1 parameterless and non return type

def add():
    a = 10
    b = 20
    result = a + b
    print (result)
add()

# type 2 with parameter and non return type 

def add (a,b):
    result = a+b 
    print (result)

x = 10
y = 20
add (x,y)

# type 3 paramterless and with return type

def add():
    a = 10
    b = 20
    result = a + b
    return result

final_value = add()
print(final_value)

# type 4 parameter with parameter and return type

def add(a,b):
    result = a + b
    return result

final_value = add(10,20)
print(final_value)



def get_stats(numbers):
    min_value = min(numbers)
    max_value = max(numbers)
    sum_value = sum(numbers)
    return min_value,max_value,sum_value

numbers = [1,2,3,4,5]
min_val, max_val, total_sum = get_stats(numbers)

print("Minimum : " ,min_val)
print("Maximum : " ,max_val)
print("Sum : ",total_sum)


def calculate(a ,b=10, c = 0):
    result = a + b
    result2 = a - b
    return result
final_value = calculate(10)
print(final_value)

#args and kwargs

def calculate (*args): # tuple ma linxa
    print(args)
    
calculate(10,20,30,40)

def calculate (**kwargs): #dictionary ma linxa
    print(kwargs)

calculate(a =10, b=20,c=30,d=40)

def calculate (*args , **kwargs): #combination
    print(kwargs)
    print(args)

calculate(1,2,3,4,5,a =10, b=20,c=30,d=40) # afai herera bujera sperate gari tuple ra dictionary banaunxa

