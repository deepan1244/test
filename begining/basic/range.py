sum_of_even = 0
sum_of_odd = 0
for x in range(0,15):#x =c 0,1
    if x % 2 ==0:
        sum_of_even = sum_of_even + x # sum_of_even = 0 + @ =2
        print("even",x)
    else:
        print("odd",x)

    print("sum of even",sum_of_even)
    print("sum_of_odd",sum_of_odd)
