# # multi= """
# # this is a multiline string.
# # you can type like this :D
# # """

# # print (multi)

# #slicing
# s = "hello world!"
# print(s[0])
# print(s[7])
# print(s[10])
# print(s[-1])
# print(s[0:5])
# print(s[:5])
# print(s[7:])
# print(s[::2]) # skip garxa (jump garyo)
# print(s[0],s[3],s[4]) 
# print(s[:5:2]) 

# print (len(s))


# x = 0
# for x in range(0,11):
#     if (x < 15):
#         print (s[x] , ":",  x )

s = "hello world"
index = 0
for x in s:
    print(x,":",index)
    index += 1