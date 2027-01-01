# #1

#a=input("Enter line : ").upper()
# countc=0
# for i in a:
#     #print(i)
#     if i>='A' and i<="Z":
#         countc+=1
# print(countc)
# #2
# counts=0
# countd=0
# for i in a:
#     if i==" ":
#         counts+=1
#     if "0">=i<="9":
#         countd+=1

# # print(countd,counts)


# #3
# c=input("Enter line : ")
# letter='A'
# b=letter.lower()

# countl=0

# for i in c:
    
#     if i==b:
#         countl+=1

# print(countl)

# #4
# d=c.lower()
# countv=0
# for i in d:
#     if i in "aeiou":
#         countv+=1
# print(countv)

# #5
# countc=0
# for i in d:
#     if(i>='a' and i=<'z'):
#         if i not in "aeiou":
#             countc+=1
# print(countc)

#6 and 8

code=input("Enter code : ")
upperc=0
lowerc=0
for i in code:
    if i>='A' and i<='Z':
        upperc+=1
    if i>='a' and i<='z':
        lowerc+=1
print("upper : ",upperc,"lower",lowerc)

#7
d=code.lower()
countc=0
countv=0
for i in d:
    if i>='a' and i<='z':
        if i not in "aeiou":
            countc+=1
        else:
            countv+=1

print(countc,countv)



