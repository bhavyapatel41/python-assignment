# #79

# s=input("Enter string: ")

# for i in range(len(s)):
#     if s[i] in s[:i]:
#         continue
#     for j in range(i+1,len(s)):
#         if s[i]==s[j]:
#             print(s[i],end=" ")
#             break

# #81

# s=input("Enter string: ")

# for i in range(len(s)):
#     if s[i] in s[:i]:
#         continue
#     for j in range(i+1,len(s)):
#         if s[i]==s[j]:
#             break
#         else:
#             print(s[i],end="")
#             break

# #82---left
# s1=input("Enter string: ")
# s2=input("Enter string: ")
# a=True
# if len(s1)!=len(s2):
#     a=False
# else:
#     for i in range(len(s1)):
#         for j in range(len(s2)):
#             if s1[i] not in s2[:j]:
#                 print(s1[i],s2[j])
#                 # a=True
        

# # if a :
# #     print("anagram")
# # else:
# #     print("not")

# #83
# s1=input("Enter string: ").split()
# s2=input("Enter string: ").split()

# for i in range(len(s1)):
    
#     for j in range(len(s2)):
#         if s1[i]==s2[j]:
#             print(s1[i])


#84

# s1=input("Enter string: ").split()

# for i in range(len(s1)):
    
#     for j in range(i+1,len(s1)):
#         if s1[i]==s1[j]:
#             print(s1[i])


# #85
# s1=input("Enter string: ").split()

# for i in range(len(s1)):
#     count=0
#     for j in range(len(s1)):
#         if s1[i]==s1[j]:
#             count+=1

#     if count==1:
#         print(s1[i]) 

#86
# s1=input("Enter string: ").split()
# p=0
# for i in s1:
#     if i==i[::-1]:
#         p+=1
#         print(i)
        
# print(p)

#87
s1=input("Enter string: ").split()
l=""
for i in s1:
    if i==i[::-1]:
      if len(i)>len(l):
        l=i

print(l)
