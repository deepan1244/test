# try:
#     x = int(input("Enter the number first : "))
#     y = int(input("Enter the number second : "))
#     result = x/y
#     print ("result",result)

# except ZeroDivisionError as e:
#     print(e)
#     print("you have ennter the zero value for number second")
#     x = int(input("Enter the number first : "))
#     y = int(input("Enter the number second : "))
#     resykt = x/y
#     print("result ", result)

# except ValueError as e:
#     print(e)
#     print("you have enter the character instead of number")
#     x = int(input ("Enter the number first : "))
#     y = int(input("Enter the number second : "))
#     result = x/y
#     print("result",result)

#def divide():

# try:
#     x = int(input("Enter the number for x : "))
#     y = int(input("Enter the number for y : "))
#     result = x/y
#     print ("result",result)

# except Exception as e:
#     print(f"error:{e}")
#     x = int(input("Enter the number for x : "))
#     y = int(input("Enter the number for y : "))
#     result = x/y

#     print ("result",result)

## Raise Custom Exceptiion to handle different cases with case Except Block

# x = int(input("Enter the age : "))
# try:
#     if x >100:
#         raise Exception("Sorry, no numbers aboue 100")
#     elif x ==0:
#         raise Exception("Sorry, age is zero")
#     elif x <0:
#         raise Exception("Sorry, age is negative")
#     print(f"my age is {x}")

# except Exception as e:
#     print(e)
#     x = int(input("Re-Enter the age : "))
#     print(f"my age is {x}")
     

## Created Custiom Exception to handle different casers

class negative_error (Exception):
    def __init__(self,message):
        super().__init__(message)

class zeroerror(Exception):
    def __init__(self,message):
        super().__init__(message)
    
x = int(input("Enter the age : "))
try:
    if x <0:
        raise negative_error("Sorry, no numbers below zero")
    
    elif x ==0:
        raise zeroerror("Sorry, age is zero")
    elif x >100:
        raise Exception("Sorry, no numbers above 100")
    print(f"My age is {x}")
    
except negative_error as e:
    print (e)
    print ("you have entered the negative number")
    x= int (input("Re_Enter the age : "))
except zeroerror as e:
    print(e)
    print("Please enter the age based on the month")
    x = int(input("Enter the age based on month"))
    #agew convert to year from month)