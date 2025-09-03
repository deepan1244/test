set1 = {1,2,3,4}
set2 = {3,4,5,6}
set3 = {3,4,5,6,7,8}

##--------union----------#
# uni = set1.union(set2,set3)
# print(uni)

# uni = set1 | set2 | set3 # simplified version
# print (uni)

##-------update-------#
# set1.update(set2)
# print(set1)

##------------intersection-------------#
# set4 = set1.intersection(set2,set3)
# print(set4)

# set4 = set1 & set2 & set3
# print(set4)

# set1.intersection_update(set2,set3) #condensed version
# print (set1)

##------------difference-------------#
# set4 = set1.difference(set2,set3)
# print(set4)

# set4 = set2 - set1
# set2.difference_update(set1)
# print(set2)

##------------symetric difference-------------#
set4 = set2.symmetric_difference(set1)
print (set4)

set4 = set2 ^ set1
print(set4)