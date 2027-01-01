# # #2
# #string=input("Enter string : ")

# # #print("a"*2)

# # # a=""

# # # for i in string:
# # #     if i>='a' and i<='z':
# # #         a=i
# # #     else:
        
# # #         print(a*int(i),end="")

# # for i in range(len(string)):
# #     if string[i].isdigit():
# #         print(string[i-1]*int(string[i]),end="")

# # print("\n")

# # #3
# # s=i

# # #5
# # s=input("Enter sentence : ")
# # word=s.split()
# # # print(len(word))
# # i=len(word)-1

# # while(i>=0):
# #     print(word[i],end=" ")
# #     i-=1


# #3

def palin(s1):
    r=""
    for i in range(len(s1)-1,-1,-1):
        r+=s1[i]

    if s1==r:
        return True
    else:
        return False

# n=int(input("Enter even length : "))

# if n%2==0:

#     c=input("Enter string : ")
#     half=n//2

#     rev1=""
#     rev2=""

#     # first = c[:half]
#     # second = c[half:]

#     #or
   
#     # for i in range(half):
#     #     rev1+=c[i]
#     # print(rev1)

#     # for i in range(half,n):
#     #     rev2+=c[i]
#     # print(rev2)

#     # for i in range(half-1,-1,-1):
#     #     rev1+=first[i]
#     # for i in range(half-1,-1,-1):
#     #         rev2+=second[i]

#     if palin(rev1) and palin(rev2):
#         print("yes")
#     else:
#         print("no")
        

    
# else:
#     print("lenght should be even")

     
#4

s=input("Enter string : ")

for i in range(len(s)):

    rev=""
    for i in range(len(s)-1,-1,-1):
        rev+=s[i]
    #print(rev)

for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        a=s[i:j]
        if palin(a):
            for k in range(len(s)-1,-1,-1):
                palin()

        #print(s[i:j])
       


