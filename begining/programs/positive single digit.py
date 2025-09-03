x = int(input("Enter a number "))
if x > 0 and x < 10:
    print (x, " is a positive single digit number.")
elif x > 10:
    print (x, " is a positive but not single digit number.")
elif x <0:
    print (x, " is negative number")
elif x == 0:
    print (x, " is zero")
